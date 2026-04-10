"""Tests for genre endpoints."""

import pytest
from httpx import AsyncClient


@pytest.mark.asyncio
async def test_duplicate_genre_409(client: AsyncClient, seed_data: dict) -> None:
    """Creating a genre with duplicate name returns 409."""
    response = await client.post(
        "/api/v1/genres",
        json={"name": "Action Test", "slug": "duplicate-slug"},
    )
    assert response.status_code == 409


@pytest.mark.asyncio
async def test_health_200(client: AsyncClient) -> None:
    """Health endpoint reports database connected."""
    response = await client.get("/health")
    assert response.status_code == 200
    assert response.json() == {"status": "ok", "db": "connected"}
