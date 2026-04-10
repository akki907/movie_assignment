"""Tests for movie endpoints."""

import pytest
from httpx import AsyncClient


@pytest.mark.asyncio
async def test_list_movies_empty(client: AsyncClient) -> None:
    """Listing movies returns an empty list when no data exists."""
    response = await client.get("/api/v1/movies")
    assert response.status_code == 200
    assert response.json() == []


@pytest.mark.asyncio
async def test_list_movies_filters(
    client: AsyncClient,
    seed_data: dict,
) -> None:
    """Filters by genre, actor, year, and search return expected rows."""
    gid = seed_data["genre_action_id"]
    response = await client.get(f"/api/v1/movies?genre_id={gid}")
    assert response.status_code == 200
    data = response.json()
    assert len(data) == 2

    aid = seed_data["actor_beta_id"]
    response = await client.get(f"/api/v1/movies?actor_id={aid}")
    assert response.status_code == 200
    assert len(response.json()) == 1

    response = await client.get("/api/v1/movies?release_year=2020")
    assert response.status_code == 200
    assert len(response.json()) == 1

    response = await client.get("/api/v1/movies?search=Searchable")
    assert response.status_code == 200
    assert len(response.json()) == 1


@pytest.mark.asyncio
async def test_get_movie_404(client: AsyncClient) -> None:
    """Unknown movie id returns 404."""
    response = await client.get("/api/v1/movies/99999")
    assert response.status_code == 404
    assert response.json()["detail"] == "Movie not found"


@pytest.mark.asyncio
async def test_create_and_delete_movie(
    client: AsyncClient,
    seed_data: dict,
) -> None:
    """POST creates a movie; DELETE removes it."""
    director_id = seed_data["director_id"]
    gid = seed_data["genre_action_id"]
    aid = seed_data["actor_alpha_id"]
    payload = {
        "title": "Brand New Film",
        "synopsis": "Synopsis text",
        "release_year": 2021,
        "poster_url": "https://placehold.co/300x450?text=New",
        "rating": 8.5,
        "runtime_minutes": 110,
        "director_id": director_id,
        "genre_ids": [gid],
        "actor_ids": [aid],
    }
    response = await client.post("/api/v1/movies", json=payload)
    assert response.status_code == 201
    body = response.json()
    movie_id = body["id"]

    delete_resp = await client.delete(f"/api/v1/movies/{movie_id}")
    assert delete_resp.status_code == 204


@pytest.mark.asyncio
async def test_release_year_invalid(client: AsyncClient) -> None:
    """Non-integer release_year yields 422."""
    response = await client.get("/api/v1/movies?release_year=abc")
    assert response.status_code == 422
