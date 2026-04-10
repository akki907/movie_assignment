"""Pytest fixtures: in-memory SQLite, async session, and HTTP client."""

from collections.abc import AsyncGenerator

import pytest
import pytest_asyncio
from httpx import ASGITransport, AsyncClient
from sqlalchemy.ext.asyncio import AsyncSession, async_sessionmaker, create_async_engine

import app.database as database_module
from app.database import get_db
from app.main import app
from app.models import Actor, Director, Genre, Movie
from app.models.base import Base


@pytest_asyncio.fixture
async def engine():
    """Create an in-memory async SQLite engine and tables."""
    eng = create_async_engine(
        "sqlite+aiosqlite:///:memory:",
        echo=False,
    )
    async with eng.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)

    yield eng
    await eng.dispose()


@pytest_asyncio.fixture
async def session_factory(engine):
    """Session factory bound to the test engine."""
    return async_sessionmaker(
        engine,
        class_=AsyncSession,
        expire_on_commit=False,
        autocommit=False,
        autoflush=False,
    )


@pytest_asyncio.fixture
async def client(engine, session_factory) -> AsyncGenerator[AsyncClient, None]:
    """Async HTTP client with overridden database engine and session."""

    async def override_get_db() -> AsyncGenerator[AsyncSession, None]:
        async with session_factory() as session:
            yield session

    app.dependency_overrides[get_db] = override_get_db

    old_engine = database_module.engine
    old_session_local = database_module.AsyncSessionLocal
    database_module.engine = engine
    database_module.AsyncSessionLocal = session_factory

    transport = ASGITransport(app=app)
    async with AsyncClient(transport=transport, base_url="http://test") as ac:
        yield ac

    database_module.engine = old_engine
    database_module.AsyncSessionLocal = old_session_local
    app.dependency_overrides.clear()


@pytest_asyncio.fixture
async def seed_data(session_factory) -> dict:
    """Minimal genres, director, actors, and movies for filter tests."""
    async with session_factory() as session:
        g_action = Genre(name="Action Test", slug="action-test")
        g_drama = Genre(name="Drama Test", slug="drama-test")
        session.add_all([g_action, g_drama])
        await session.flush()

        d1 = Director(name="Test Director", bio="Bio", birth_year=1970, photo_url=None)
        session.add(d1)
        await session.flush()

        a1 = Actor(name="Alpha Actor", bio="A", birth_year=1980, photo_url=None)
        a2 = Actor(name="Beta Actor", bio="B", birth_year=1982, photo_url=None)
        session.add_all([a1, a2])
        await session.flush()

        m1 = Movie(
            title="Searchable Unique Title",
            synopsis="A test synopsis",
            release_year=2020,
            poster_url="https://placehold.co/300x450?text=Test",
            rating=8.0,
            runtime_minutes=120,
            director_id=d1.id,
            genres=[g_action, g_drama],
            actors=[a1, a2],
        )
        m2 = Movie(
            title="Other Film",
            synopsis="Another",
            release_year=2019,
            poster_url=None,
            rating=7.0,
            runtime_minutes=100,
            director_id=d1.id,
            genres=[g_action],
            actors=[a1],
        )
        session.add_all([m1, m2])
        await session.commit()

        return {
            "genre_action_id": g_action.id,
            "genre_drama_id": g_drama.id,
            "director_id": d1.id,
            "actor_alpha_id": a1.id,
            "actor_beta_id": a2.id,
            "movie_2020_id": m1.id,
            "movie_2019_id": m2.id,
        }
