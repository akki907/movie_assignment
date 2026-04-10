"""Async CRUD operations for actors."""

from sqlalchemy import func, select
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.orm import selectinload

from app.models import Actor, Movie, movie_actors, movie_genres
from app.schemas.actor import ActorCreate, ActorUpdate


def _actor_list_base_query():
    """Base select for actor listing (before search/order)."""
    return select(Actor).options(
        selectinload(Actor.movies).selectinload(Movie.genres),
        selectinload(Actor.movies).selectinload(Movie.director),
    )


def _apply_actor_filters(
    stmt,
    *,
    movie_id: int | None,
    genre_id: int | None,
    search: str | None,
):
    """Apply movie, genre, and search filters to an actor query."""
    if movie_id is not None and genre_id is not None:
        stmt = (
            stmt.join(movie_actors, movie_actors.c.actor_id == Actor.id)
            .join(Movie, Movie.id == movie_actors.c.movie_id)
            .join(movie_genres, movie_genres.c.movie_id == Movie.id)
            .where(movie_actors.c.movie_id == movie_id)
            .where(movie_genres.c.genre_id == genre_id)
            .distinct()
        )
    elif movie_id is not None:
        stmt = stmt.join(movie_actors, movie_actors.c.actor_id == Actor.id).where(
            movie_actors.c.movie_id == movie_id
        )
    elif genre_id is not None:
        stmt = (
            stmt.join(movie_actors, movie_actors.c.actor_id == Actor.id)
            .join(Movie, Movie.id == movie_actors.c.movie_id)
            .join(movie_genres, movie_genres.c.movie_id == Movie.id)
            .where(movie_genres.c.genre_id == genre_id)
            .distinct()
        )
    if search:
        pattern = f"%{search}%"
        stmt = stmt.where(Actor.name.ilike(pattern))
    return stmt


async def list_actors(
    db: AsyncSession,
    *,
    movie_id: int | None,
    genre_id: int | None,
    search: str | None,
    skip: int,
    limit: int,
) -> list[Actor]:
    """List actors with optional filters and case-insensitive name search."""
    stmt = _apply_actor_filters(
        _actor_list_base_query(),
        movie_id=movie_id,
        genre_id=genre_id,
        search=search,
    )
    stmt = stmt.order_by(Actor.name).offset(skip).limit(limit)
    result = await db.execute(stmt)
    return list(result.scalars().unique().all())


async def count_actors(
    db: AsyncSession,
    *,
    movie_id: int | None,
    genre_id: int | None,
    search: str | None,
) -> int:
    """Count actors matching filters."""
    inner = _apply_actor_filters(
        select(Actor.id).select_from(Actor),
        movie_id=movie_id,
        genre_id=genre_id,
        search=search,
    )
    stmt = select(func.count()).select_from(inner.subquery())
    return int((await db.execute(stmt)).scalar_one())


async def get_actor_by_id(db: AsyncSession, actor_id: int) -> Actor | None:
    """Fetch an actor with movies, genres, and directors loaded."""
    stmt = (
        select(Actor)
        .where(Actor.id == actor_id)
        .options(
            selectinload(Actor.movies).selectinload(Movie.genres),
            selectinload(Actor.movies).selectinload(Movie.director),
            selectinload(Actor.movies).selectinload(Movie.actors),
        )
    )
    result = await db.execute(stmt)
    return result.scalar_one_or_none()


async def create_actor(db: AsyncSession, data: ActorCreate) -> Actor:
    """Create an actor."""
    actor = Actor(
        name=data.name,
        bio=data.bio,
        birth_year=data.birth_year,
        photo_url=data.photo_url,
    )
    db.add(actor)
    await db.commit()
    await db.refresh(actor)
    return actor


async def update_actor(
    db: AsyncSession,
    actor_id: int,
    data: ActorUpdate,
) -> Actor | None:
    """Update an actor with non-null fields."""
    actor = await get_actor_by_id(db, actor_id)
    if actor is None:
        return None
    payload = data.model_dump(exclude_unset=True)
    for key, value in payload.items():
        setattr(actor, key, value)
    await db.commit()
    await db.refresh(actor)
    return actor


async def delete_actor(db: AsyncSession, actor_id: int) -> bool:
    """Delete an actor by id."""
    actor = await get_actor_by_id(db, actor_id)
    if actor is None:
        return False
    await db.delete(actor)
    await db.commit()
    return True
