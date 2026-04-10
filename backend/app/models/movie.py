"""Movie ORM model."""

from __future__ import annotations

from datetime import datetime

from sqlalchemy import DateTime, Float, ForeignKey, Integer, String, func
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.models.associations import movie_actors, movie_genres
from app.models.base import Base


class Movie(Base):
    """A film."""

    __tablename__ = "movies"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    title: Mapped[str] = mapped_column(String(300), nullable=False, index=True)
    synopsis: Mapped[str | None] = mapped_column(String(8000), nullable=True)
    release_year: Mapped[int] = mapped_column(Integer, nullable=False, index=True)
    poster_url: Mapped[str | None] = mapped_column(String(2000), nullable=True)
    rating: Mapped[float] = mapped_column(Float, nullable=False)
    runtime_minutes: Mapped[int | None] = mapped_column(Integer, nullable=True)
    director_id: Mapped[int] = mapped_column(
        Integer,
        ForeignKey("directors.id", ondelete="RESTRICT"),
        nullable=False,
        index=True,
    )
    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        server_default=func.now(),
        nullable=False,
    )

    director: Mapped["Director"] = relationship(
        "Director",
        back_populates="movies",
    )
    genres: Mapped[list["Genre"]] = relationship(
        secondary=movie_genres,
        back_populates="movies",
    )
    actors: Mapped[list["Actor"]] = relationship(
        secondary=movie_actors,
        back_populates="movies",
    )
