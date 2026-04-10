"""FastAPI application entrypoint."""

from contextlib import asynccontextmanager

from fastapi import FastAPI, HTTPException, status
from fastapi.middleware.cors import CORSMiddleware
from sqlalchemy import text

from app import database as database_module
from app.routers import actors, directors, genres, movies


@asynccontextmanager
async def lifespan(_app: FastAPI):
    """Application lifespan handler."""
    yield


app = FastAPI(
    title="Movie Explorer API",
    version="0.1.0",
    lifespan=lifespan,
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:3000",
        "http://127.0.0.1:3000",
        "http://localhost:5173",
        "http://127.0.0.1:5173",
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(movies.router, prefix="/api/v1")
app.include_router(actors.router, prefix="/api/v1")
app.include_router(directors.router, prefix="/api/v1")
app.include_router(genres.router, prefix="/api/v1")


@app.get("/health")
async def health_check():
    """Liveness probe with database connectivity check."""
    try:
        async with database_module.engine.begin() as conn:
            await conn.execute(text("SELECT 1"))
    except Exception as exc:
        raise HTTPException(
            status_code=status.HTTP_503_SERVICE_UNAVAILABLE,
            detail="Database unavailable",
        ) from exc
    return {"status": "ok", "db": "connected"}
