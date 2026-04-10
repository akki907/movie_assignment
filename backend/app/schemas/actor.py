"""Pydantic schemas for actors."""

from pydantic import BaseModel, ConfigDict, Field


class ActorBase(BaseModel):
    """Shared actor fields."""

    name: str = Field(..., min_length=1, max_length=200)
    bio: str | None = Field(None, max_length=4000)
    birth_year: int | None = Field(None, ge=1800, le=2100)
    photo_url: str | None = Field(None, max_length=2000)


class ActorCreate(ActorBase):
    """Payload for creating an actor."""

    pass


class ActorUpdate(BaseModel):
    """Payload for updating an actor (partial)."""

    name: str | None = Field(None, min_length=1, max_length=200)
    bio: str | None = Field(None, max_length=4000)
    birth_year: int | None = Field(None, ge=1800, le=2100)
    photo_url: str | None = Field(None, max_length=2000)


class ActorRead(ActorBase):
    """Actor returned from the API."""

    model_config = ConfigDict(from_attributes=True)

    id: int
