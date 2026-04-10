"""Async CRUD operations for movies."""

from sqlalchemy import func, or_, select
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.orm import selectinload

from app.models import Actor, Genre, Movie, movie_actors, movie_genres
from app.schemas.movie import MovieCreate, MovieUpdate


def _movie_list_options():
    """Eager loading for movie list/detail."""
    return (
        selectinload(Movie.director),
        selectinload(Movie.genres),
        selectinload(Movie.actors),
    )


def _apply_movie_filters(
    stmt,
    *,
    genre_id: int | None,
    director_id: int | None,
    actor_id: int | None,
    release_year: int | None,
    search: str | None,
):
    """Apply filters to a movie query or id subquery."""
    if genre_id is not None:
        stmt = stmt.join(movie_genres, movie_genres.c.movie_id == Movie.id).where(
            movie_genres.c.genre_id == genre_id
        )
    if director_id is not None:
        stmt = stmt.where(Movie.director_id == director_id)
    if actor_id is not None:
        stmt = stmt.join(movie_actors, movie_actors.c.movie_id == Movie.id).where(
            movie_actors.c.actor_id == actor_id
        )
    if release_year is not None:
        stmt = stmt.where(Movie.release_year == release_year)
    if search:
        pattern = f"%{search}%"
        stmt = stmt.where(
            or_(
                Movie.title.ilike(pattern),
                Movie.synopsis.ilike(pattern),
            )
        )
    if genre_id is not None or actor_id is not None:
        stmt = stmt.distinct()
    return stmt


async def list_movies(
    db: AsyncSession,
    *,
    genre_id: int | None,
    director_id: int | None,
    actor_id: int | None,
    release_year: int | None,
    search: str | None,
    skip: int,
    limit: int,
) -> list[Movie]:
    """List movies with optional filters and title search."""
    stmt = select(Movie).options(*_movie_list_options())
    stmt = _apply_movie_filters(
        stmt,
        genre_id=genre_id,
        director_id=director_id,
        actor_id=actor_id,
        release_year=release_year,
        search=search,
    )
    stmt = (
        stmt.order_by(Movie.release_year.desc(), Movie.title).offset(skip).limit(limit)
    )
    result = await db.execute(stmt)
    return list(result.scalars().unique().all())


async def count_movies(
    db: AsyncSession,
    *,
    genre_id: int | None,
    director_id: int | None,
    actor_id: int | None,
    release_year: int | None,
    search: str | None,
) -> int:
    """Count movies matching filters."""
    inner = _apply_movie_filters(
        select(Movie.id).select_from(Movie),
        genre_id=genre_id,
        director_id=director_id,
        actor_id=actor_id,
        release_year=release_year,
        search=search,
    )
    stmt = select(func.count()).select_from(inner.subquery())
    return int((await db.execute(stmt)).scalar_one())


async def get_movie_by_id(db: AsyncSession, movie_id: int) -> Movie | None:
    """Fetch a single movie with director, genres, and actors."""
    stmt = select(Movie).where(Movie.id == movie_id).options(*_movie_list_options())
    result = await db.execute(stmt)
    return result.scalar_one_or_none()


async def create_movie(db: AsyncSession, data: MovieCreate) -> Movie:
    """Create a movie and associate genres and actors."""
    movie = Movie(
        title=data.title,
        synopsis=data.synopsis,
        release_year=data.release_year,
        poster_url=data.poster_url,
        rating=data.rating,
        runtime_minutes=data.runtime_minutes,
        director_id=data.director_id,
    )
    if data.genre_ids:
        genres_result = await db.execute(
            select(Genre).where(Genre.id.in_(data.genre_ids)),
        )
        movie.genres = list(genres_result.scalars().all())
    if data.actor_ids:
        actors_result = await db.execute(
            select(Actor).where(Actor.id.in_(data.actor_ids)),
        )
        movie.actors = list(actors_result.scalars().all())
    db.add(movie)
    await db.commit()
    stmt = select(Movie).where(Movie.id == movie.id).options(*_movie_list_options())
    refreshed = (await db.execute(stmt)).scalar_one()
    return refreshed


async def update_movie(
    db: AsyncSession,
    movie_id: int,
    data: MovieUpdate,
) -> Movie | None:
    """Update a movie."""
    movie = await get_movie_by_id(db, movie_id)
    if movie is None:
        return None
    payload = data.model_dump(exclude_unset=True)
    genre_ids = payload.pop("genre_ids", None)
    actor_ids = payload.pop("actor_ids", None)
    for key, value in payload.items():
        setattr(movie, key, value)
    if genre_ids is not None:
        genres_result = await db.execute(select(Genre).where(Genre.id.in_(genre_ids)))
        movie.genres = list(genres_result.scalars().all())
    if actor_ids is not None:
        actors_result = await db.execute(select(Actor).where(Actor.id.in_(actor_ids)))
        movie.actors = list(actors_result.scalars().all())
    await db.commit()
    stmt = select(Movie).where(Movie.id == movie_id).options(*_movie_list_options())
    return (await db.execute(stmt)).scalar_one_or_none()


async def delete_movie(db: AsyncSession, movie_id: int) -> bool:
    """Delete a movie by id."""
    movie = await get_movie_by_id(db, movie_id)
    if movie is None:
        return False
    await db.delete(movie)
    await db.commit()
    return True
