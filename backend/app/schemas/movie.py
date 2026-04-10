"""Pydantic schemas for movies."""

from pydantic import BaseModel, ConfigDict, Field

from app.schemas.actor import ActorRead
from app.schemas.director import DirectorRead
from app.schemas.genre import GenreRead


class MovieBase(BaseModel):
    """Shared movie fields."""

    title: str = Field(..., min_length=1, max_length=300)
    synopsis: str | None = Field(None, max_length=8000)
    release_year: int = Field(..., ge=1800, le=2100)
    poster_url: str | None = Field(None, max_length=2000)
    rating: float = Field(..., ge=0, le=10)
    runtime_minutes: int | None = Field(None, ge=1, le=1000)
    director_id: int = Field(..., ge=1)


class MovieCreate(MovieBase):
    """Payload for creating a movie."""

    genre_ids: list[int] = Field(default_factory=list)
    actor_ids: list[int] = Field(default_factory=list)


class MovieUpdate(BaseModel):
    """Payload for updating a movie (partial)."""

    title: str | None = Field(None, min_length=1, max_length=300)
    synopsis: str | None = Field(None, max_length=8000)
    release_year: int | None = Field(None, ge=1800, le=2100)
    poster_url: str | None = Field(None, max_length=2000)
    rating: float | None = Field(None, ge=0, le=10)
    runtime_minutes: int | None = Field(None, ge=1, le=1000)
    director_id: int | None = Field(None, ge=1)
    genre_ids: list[int] | None = None
    actor_ids: list[int] | None = None


class MovieRead(MovieBase):
    """Movie returned from the API with nested relations."""

    model_config = ConfigDict(from_attributes=True)

    id: int
    director: DirectorRead
    genres: list[GenreRead]
    actors: list[ActorRead]


class MovieListRead(BaseModel):
    """Movie in list responses (lighter nested data)."""

    model_config = ConfigDict(from_attributes=True)

    id: int
    title: str
    synopsis: str | None
    release_year: int
    poster_url: str | None
    rating: float
    runtime_minutes: int | None
    director_id: int
    director: DirectorRead
    genres: list[GenreRead]
    actors: list[ActorRead]


class ActorDetailRead(ActorRead):
    """Actor with filmography."""

    movies: list[MovieRead]


class DirectorDetailRead(DirectorRead):
    """Director with filmography."""

    movies: list[MovieRead]
