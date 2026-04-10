"""Director API routes."""

from fastapi import APIRouter, Depends, HTTPException, Query, status
from sqlalchemy.ext.asyncio import AsyncSession

from app.crud import director as director_crud
from app.database import get_db
from app.schemas.director import DirectorCreate, DirectorRead, DirectorUpdate
from app.schemas.movie import DirectorDetailRead

router = APIRouter(prefix="/directors", tags=["directors"])


@router.get("", response_model=list[DirectorRead])
async def list_directors(
    db: AsyncSession = Depends(get_db),
    search: str | None = Query(None),
    skip: int = Query(0, ge=0),
    limit: int = Query(50, ge=1, le=200),
) -> list[DirectorRead]:
    """List directors with optional name search."""
    directors = await director_crud.list_directors(
        db,
        search=search,
        skip=skip,
        limit=limit,
    )
    return [DirectorRead.model_validate(d) for d in directors]


@router.get("/{director_id}", response_model=DirectorDetailRead)
async def get_director(
    director_id: int,
    db: AsyncSession = Depends(get_db),
) -> DirectorDetailRead:
    """Retrieve a single director by id."""
    director = await director_crud.get_director_by_id(db, director_id)
    if director is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Director not found",
        )
    return DirectorDetailRead.model_validate(director)


@router.post("", response_model=DirectorRead, status_code=status.HTTP_201_CREATED)
async def create_director(
    payload: DirectorCreate,
    db: AsyncSession = Depends(get_db),
) -> DirectorRead:
    """Create a director."""
    director = await director_crud.create_director(db, payload)
    return DirectorRead.model_validate(director)


@router.put("/{director_id}", response_model=DirectorRead)
async def update_director(
    director_id: int,
    payload: DirectorUpdate,
    db: AsyncSession = Depends(get_db),
) -> DirectorRead:
    """Update a director."""
    director = await director_crud.update_director(db, director_id, payload)
    if director is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Director not found",
        )
    return DirectorRead.model_validate(director)


@router.delete("/{director_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_director(
    director_id: int,
    db: AsyncSession = Depends(get_db),
) -> None:
    """Delete a director."""
    director = await director_crud.get_director_by_id(db, director_id)
    if director is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Director not found",
        )
    if director.movies:
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail="Cannot delete director with existing movies",
        )
    await director_crud.delete_director(db, director_id)
