"""Async CRUD operations for directors."""

from sqlalchemy import func, select
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.orm import selectinload

from app.models import Director, Movie
from app.schemas.director import DirectorCreate, DirectorUpdate


async def list_directors(
    db: AsyncSession,
    *,
    search: str | None,
    skip: int,
    limit: int,
) -> list[Director]:
    """List directors with optional case-insensitive name search."""
    stmt = select(Director).options(selectinload(Director.movies))
    if search:
        pattern = f"%{search}%"
        stmt = stmt.where(Director.name.ilike(pattern))
    stmt = stmt.order_by(Director.name).offset(skip).limit(limit)
    result = await db.execute(stmt)
    return list(result.scalars().unique().all())


async def count_directors(db: AsyncSession, *, search: str | None) -> int:
    """Count directors matching filters."""
    stmt = select(func.count()).select_from(Director)
    if search:
        pattern = f"%{search}%"
        stmt = stmt.where(Director.name.ilike(pattern))
    return int((await db.execute(stmt)).scalar_one())


async def get_director_by_id(db: AsyncSession, director_id: int) -> Director | None:
    """Fetch a director with movies loaded."""
    stmt = (
        select(Director)
        .where(Director.id == director_id)
        .options(
            selectinload(Director.movies).selectinload(Movie.genres),
            selectinload(Director.movies).selectinload(Movie.actors),
        )
    )
    result = await db.execute(stmt)
    return result.scalar_one_or_none()


async def create_director(db: AsyncSession, data: DirectorCreate) -> Director:
    """Create a director."""
    director = Director(
        name=data.name,
        bio=data.bio,
        birth_year=data.birth_year,
        photo_url=data.photo_url,
    )
    db.add(director)
    await db.commit()
    await db.refresh(director)
    return director


async def update_director(
    db: AsyncSession,
    director_id: int,
    data: DirectorUpdate,
) -> Director | None:
    """Update a director with non-null fields."""
    director = await get_director_by_id(db, director_id)
    if director is None:
        return None
    payload = data.model_dump(exclude_unset=True)
    for key, value in payload.items():
        setattr(director, key, value)
    await db.commit()
    await db.refresh(director)
    return director


async def delete_director(db: AsyncSession, director_id: int) -> bool:
    """Delete a director if no movies reference them."""
    director = await get_director_by_id(db, director_id)
    if director is None:
        return False
    await db.delete(director)
    await db.commit()
    return True
