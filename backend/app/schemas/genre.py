"""Pydantic schemas for genres."""

from pydantic import BaseModel, ConfigDict, Field


class GenreBase(BaseModel):
    """Shared genre fields."""

    name: str = Field(..., min_length=1, max_length=120)
    slug: str = Field(..., min_length=1, max_length=140)


class GenreCreate(GenreBase):
    """Payload for creating a genre."""

    pass


class GenreRead(GenreBase):
    """Genre returned from the API."""

    model_config = ConfigDict(from_attributes=True)

    id: int


class GenreWithCountRead(GenreRead):
    """Genre with number of associated movies."""

    movie_count: int


class GenreDetailRead(GenreRead):
    """Genre detail without nested movies (use paginated list separately)."""

    pass
