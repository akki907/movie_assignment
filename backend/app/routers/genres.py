"""Genre API routes."""

from fastapi import APIRouter, Depends, HTTPException, Query, status
from sqlalchemy.exc import IntegrityError
from sqlalchemy.ext.asyncio import AsyncSession

from app.crud import genre as genre_crud
from app.database import get_db
from app.schemas.genre import GenreCreate, GenreRead, GenreWithCountRead
from app.schemas.movie import MovieRead

router = APIRouter(prefix="/genres", tags=["genres"])


@router.get("", response_model=list[GenreWithCountRead])
async def list_genres(
    db: AsyncSession = Depends(get_db),
) -> list[GenreWithCountRead]:
    """List all genres with movie counts."""
    rows = await genre_crud.list_genres_with_counts(db)
    return [
        GenreWithCountRead(
            id=g.id,
            name=g.name,
            slug=g.slug,
            movie_count=cnt,
        )
        for g, cnt in rows
    ]


@router.get("/{genre_id}")
async def get_genre(
    genre_id: int,
    db: AsyncSession = Depends(get_db),
    skip: int = Query(0, ge=0),
    limit: int = Query(20, ge=1, le=200),
) -> dict:
    """Return a genre with paginated movies in that genre."""
    genre, movies, total = await genre_crud.get_genre_with_movies(
        db,
        genre_id,
        skip=skip,
        limit=limit,
    )
    if genre is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Genre not found",
        )
    return {
        "genre": GenreRead.model_validate(genre).model_dump(),
        "movie_count": total,
        "skip": skip,
        "limit": limit,
        "movies": [MovieRead.model_validate(m).model_dump() for m in movies],
    }


@router.post("", response_model=GenreRead, status_code=status.HTTP_201_CREATED)
async def create_genre(
    payload: GenreCreate,
    db: AsyncSession = Depends(get_db),
) -> GenreRead:
    """Create a genre."""
    try:
        genre = await genre_crud.create_genre(db, payload)
    except IntegrityError:
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail="Genre with this name or slug already exists",
        ) from None
    return GenreRead.model_validate(genre)


@router.delete("/{genre_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_genre(
    genre_id: int,
    db: AsyncSession = Depends(get_db),
) -> None:
    """Delete a genre."""
    deleted = await genre_crud.delete_genre(db, genre_id)
    if not deleted:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Genre not found",
        )
