# Movie Explorer Platform

A full-stack movie discovery application with PostgreSQL, FastAPI, and a React + Vite frontend. Browse movies, explore cast and directors, filter by genre, year, and search, save favorites in the browser, and switch between dark (default) and light themes.

## Features

- **Movies**: Paginated listing with filters (genre, director, actor, release year, text search), detail pages with cast and synopsis, poster fallbacks when images fail.
- **People**: Actor and director profile pages with filmography tabs; directors include an extended “About” tab.
- **Genres**: Genre list with movie counts; clicking a genre opens the home page with that genre pre-selected (`/?genre_id=`).
- **Favorites**: Heart toggle on movie cards; favorites stored in `localStorage` and shown on a dedicated page with empty state when none are saved.
- **Theming**: Dark-first UI (slate) via CSS variables and `next-themes`, with a navbar toggle.
- **API**: REST API under `/api/v1`, OpenAPI docs at `/docs`.
- **Health**: `GET /health` returns `{"status":"ok","db":"connected"}` after a live `SELECT 1` against PostgreSQL.

## Prerequisites

- Docker Desktop (for one-command run)
- Node.js 20+ (for local frontend development)
- Python 3.11+ and [uv](https://github.com/astral-sh/uv) (for local backend development)

## Quick start (Docker)

From the repository root:

```bash
docker compose up --build
```

- Frontend: http://localhost:3000  
- Backend API: http://localhost:8000  
- Swagger UI: http://localhost:8000/docs  

The stack waits for PostgreSQL to become healthy before starting the backend. The backend runs migrations, seeds sample data, then serves the API.

## Manual backend setup

Install uv (if needed):

```bash
curl -LsSf https://astral.sh/uv/install.sh | sh
```

```bash
cd backend
uv sync --extra dev
```

Set `DATABASE_URL` and `SYNC_DATABASE_URL` to point at your PostgreSQL instance (for local Postgres on the default port, use `localhost` instead of `db`). Example:

```bash
export DATABASE_URL=postgresql+asyncpg://movieuser:moviepass@localhost:5432/moviedb
export SYNC_DATABASE_URL=postgresql+psycopg2://movieuser:moviepass@localhost:5432/moviedb
```

```bash
uv run alembic upgrade head
uv run python -m app.seed
uv run uvicorn app.main:app --reload
```

## Manual frontend setup

```bash
cd frontend
npm install
npm run dev
```

For local development, either:

- Leave `VITE_API_URL` unset and rely on the Vite dev server proxy (`/api` → `http://127.0.0.1:8000`), or  
- Set `VITE_API_URL=http://localhost:8000` in `.env` so Axios calls the API directly (CORS is enabled on the backend).

## Tests

**Backend**

```bash
cd backend
uv run pytest tests/ -v
```

**Frontend**

```bash
cd frontend
npm test
```

## Lint

**Backend**

```bash
cd backend
uv run ruff check app/
uv run black app/
```

**Frontend**

```bash
cd frontend
npm run lint
```

## Environment variables

| Variable | Description | Example (Docker backend) |
|----------|-------------|---------------------------|
| `DATABASE_URL` | Async SQLAlchemy URL (asyncpg) | `postgresql+asyncpg://movieuser:moviepass@db:5432/moviedb` |
| `SYNC_DATABASE_URL` | Sync URL for Alembic (psycopg2) | `postgresql+psycopg2://movieuser:moviepass@db:5432/moviedb` |
| `VITE_API_URL` | Axios base URL for the SPA (build-time for Vite) | `http://localhost:8000` or empty for same-origin `/api` |

## Postgres (GUI clients)

When using Docker Compose defaults:

- **Host**: `localhost`  
- **Port**: `5432`  

Credentials: user `movieuser`, password `moviepass`, database `moviedb`.

## Edge cases (behavior)

| Case | Behavior |
|------|----------|
| No movies match filters | API returns `200` and `[]`; home page shows an empty state with “No movies found”. |
| Invalid movie id | `404` with `{"detail":"Movie not found"}`. |
| Duplicate genre name/slug | `409` on `POST /api/v1/genres`. |
| Missing poster | `img` `onError` sets a `placehold.co` fallback. |
| No favorites | Favorites page shows heart icon, message, and “Browse movies” button. |
| API unreachable | `ErrorMessage` with retry (React Query refetch). |
| Invalid `release_year` query | `422` (Pydantic validation). |
| Database not ready | Compose `depends_on` with `condition: service_healthy` on `db`. |
| Search with special characters | Safe parameterized `ilike` queries. |
| Health | `/health` uses `SELECT 1`; returns `503` if the database is unavailable. |

## Project structure

```
movie-explorer/
├── backend/          # FastAPI, SQLAlchemy, Alembic, uv
├── frontend/         # React 18, Vite, Tailwind, shadcn/ui
├── docker-compose.yml
└── README.md
```

See the brief tree in the original specification for file-level detail (`app/`, `src/`, etc.).
