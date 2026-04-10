"""Movie API routes."""

from fastapi import APIRouter, Depends, HTTPException, Query, status
from sqlalchemy.ext.asyncio import AsyncSession

from app.crud import movie as movie_crud
from app.database import get_db
from app.schemas.movie import MovieCreate, MovieRead, MovieUpdate

router = APIRouter(prefix="/movies", tags=["movies"])


@router.get("", response_model=list[MovieRead])
async def list_movies(
    db: AsyncSession = Depends(get_db),
    genre_id: int | None = Query(None, ge=1),
    director_id: int | None = Query(None, ge=1),
    actor_id: int | None = Query(None, ge=1),
    release_year: int | None = Query(None, ge=1800, le=2100),
    search: str | None = Query(None),
    skip: int = Query(0, ge=0),
    limit: int = Query(50, ge=1, le=200),
) -> list[MovieRead]:
    """List movies with optional filters."""
    movies = await movie_crud.list_movies(
        db,
        genre_id=genre_id,
        director_id=director_id,
        actor_id=actor_id,
        release_year=release_year,
        search=search,
        skip=skip,
        limit=limit,
    )
    return [MovieRead.model_validate(m) for m in movies]


@router.get("/{movie_id}", response_model=MovieRead)
async def get_movie(
    movie_id: int,
    db: AsyncSession = Depends(get_db),
) -> MovieRead:
    """Retrieve a single movie by id."""
    movie = await movie_crud.get_movie_by_id(db, movie_id)
    if movie is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Movie not found",
        )
    return MovieRead.model_validate(movie)


@router.post("", response_model=MovieRead, status_code=status.HTTP_201_CREATED)
async def create_movie(
    payload: MovieCreate,
    db: AsyncSession = Depends(get_db),
) -> MovieRead:
    """Create a movie."""
    from app.crud import director as director_crud

    director = await director_crud.get_director_by_id(db, payload.director_id)
    if director is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Director not found",
        )
    movie = await movie_crud.create_movie(db, payload)
    return MovieRead.model_validate(movie)


@router.put("/{movie_id}", response_model=MovieRead)
async def update_movie(
    movie_id: int,
    payload: MovieUpdate,
    db: AsyncSession = Depends(get_db),
) -> MovieRead:
    """Update a movie."""
    from app.crud import director as director_crud

    if payload.director_id is not None:
        director = await director_crud.get_director_by_id(db, payload.director_id)
        if director is None:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Director not found",
            )
    movie = await movie_crud.update_movie(db, movie_id, payload)
    if movie is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Movie not found",
        )
    return MovieRead.model_validate(movie)


@router.delete("/{movie_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_movie(
    movie_id: int,
    db: AsyncSession = Depends(get_db),
) -> None:
    """Delete a movie."""
    deleted = await movie_crud.delete_movie(db, movie_id)
    if not deleted:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Movie not found",
        )
