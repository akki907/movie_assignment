"""Actor API routes."""

from fastapi import APIRouter, Depends, HTTPException, Query, status
from sqlalchemy.ext.asyncio import AsyncSession

from app.crud import actor as actor_crud
from app.database import get_db
from app.schemas.actor import ActorCreate, ActorRead, ActorUpdate
from app.schemas.movie import ActorDetailRead

router = APIRouter(prefix="/actors", tags=["actors"])


@router.get("", response_model=list[ActorRead])
async def list_actors(
    db: AsyncSession = Depends(get_db),
    movie_id: int | None = Query(None, ge=1),
    genre_id: int | None = Query(None, ge=1),
    search: str | None = Query(None),
    skip: int = Query(0, ge=0),
    limit: int = Query(50, ge=1, le=200),
) -> list[ActorRead]:
    """List actors with optional filters."""
    actors = await actor_crud.list_actors(
        db,
        movie_id=movie_id,
        genre_id=genre_id,
        search=search,
        skip=skip,
        limit=limit,
    )
    return [ActorRead.model_validate(a) for a in actors]


@router.get("/{actor_id}", response_model=ActorDetailRead)
async def get_actor(
    actor_id: int,
    db: AsyncSession = Depends(get_db),
) -> ActorDetailRead:
    """Retrieve a single actor by id."""
    actor = await actor_crud.get_actor_by_id(db, actor_id)
    if actor is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Actor not found",
        )
    return ActorDetailRead.model_validate(actor)


@router.post("", response_model=ActorRead, status_code=status.HTTP_201_CREATED)
async def create_actor(
    payload: ActorCreate,
    db: AsyncSession = Depends(get_db),
) -> ActorRead:
    """Create an actor."""
    actor = await actor_crud.create_actor(db, payload)
    return ActorRead.model_validate(actor)


@router.put("/{actor_id}", response_model=ActorRead)
async def update_actor(
    actor_id: int,
    payload: ActorUpdate,
    db: AsyncSession = Depends(get_db),
) -> ActorRead:
    """Update an actor."""
    actor = await actor_crud.update_actor(db, actor_id, payload)
    if actor is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Actor not found",
        )
    return ActorRead.model_validate(actor)


@router.delete("/{actor_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_actor(
    actor_id: int,
    db: AsyncSession = Depends(get_db),
) -> None:
    """Delete an actor."""
    deleted = await actor_crud.delete_actor(db, actor_id)
    if not deleted:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Actor not found",
        )
