"""Async CRUD operations for genres."""

from sqlalchemy import func, select
from sqlalchemy.exc import IntegrityError
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.orm import selectinload

from app.models import Genre, Movie, movie_genres
from app.schemas.genre import GenreCreate


async def list_genres_with_counts(db: AsyncSession) -> list[tuple[Genre, int]]:
    """Return all genres with movie counts."""
    count_expr = func.count(movie_genres.c.movie_id)
    stmt = (
        select(Genre, count_expr)
        .outerjoin(movie_genres, movie_genres.c.genre_id == Genre.id)
        .group_by(Genre.id)
        .order_by(Genre.name)
    )
    result = await db.execute(stmt)
    return [(row[0], int(row[1])) for row in result.all()]


async def get_genre_by_id(db: AsyncSession, genre_id: int) -> Genre | None:
    """Fetch a single genre by id."""
    stmt = select(Genre).where(Genre.id == genre_id)
    result = await db.execute(stmt)
    return result.scalar_one_or_none()


async def get_genre_with_movies(
    db: AsyncSession,
    genre_id: int,
    skip: int,
    limit: int,
) -> tuple[Genre | None, list[Movie], int]:
    """Return genre, paginated movies in that genre, and total movie count."""
    genre = await get_genre_by_id(db, genre_id)
    if genre is None:
        return None, [], 0

    count_stmt = (
        select(func.count())
        .select_from(movie_genres)
        .where(movie_genres.c.genre_id == genre_id)
    )
    total = int((await db.execute(count_stmt)).scalar_one())

    movies_stmt = (
        select(Movie)
        .join(movie_genres, movie_genres.c.movie_id == Movie.id)
        .where(movie_genres.c.genre_id == genre_id)
        .options(
            selectinload(Movie.director),
            selectinload(Movie.genres),
            selectinload(Movie.actors),
        )
        .order_by(Movie.release_year.desc(), Movie.title)
        .offset(skip)
        .limit(limit)
    )
    movies_result = await db.execute(movies_stmt)
    movies = list(movies_result.scalars().unique().all())
    return genre, movies, total


async def create_genre(db: AsyncSession, data: GenreCreate) -> Genre:
    """Create a genre; raises IntegrityError on duplicate name or slug."""
    genre = Genre(name=data.name, slug=data.slug)
    db.add(genre)
    try:
        await db.commit()
    except IntegrityError:
        await db.rollback()
        raise
    await db.refresh(genre)
    return genre


async def delete_genre(db: AsyncSession, genre_id: int) -> bool:
    """Delete a genre by id. Returns True if deleted."""
    genre = await get_genre_by_id(db, genre_id)
    if genre is None:
        return False
    await db.delete(genre)
    await db.commit()
    return True
