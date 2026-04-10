"""Pydantic schemas for directors."""

from pydantic import BaseModel, ConfigDict, Field


class DirectorBase(BaseModel):
    """Shared director fields."""

    name: str = Field(..., min_length=1, max_length=200)
    bio: str | None = Field(None, max_length=4000)
    birth_year: int | None = Field(None, ge=1800, le=2100)
    photo_url: str | None = Field(None, max_length=2000)


class DirectorCreate(DirectorBase):
    """Payload for creating a director."""

    pass


class DirectorUpdate(BaseModel):
    """Payload for updating a director (partial)."""

    name: str | None = Field(None, min_length=1, max_length=200)
    bio: str | None = Field(None, max_length=4000)
    birth_year: int | None = Field(None, ge=1800, le=2100)
    photo_url: str | None = Field(None, max_length=2000)


class DirectorRead(DirectorBase):
    """Director returned from the API."""

    model_config = ConfigDict(from_attributes=True)

    id: int
