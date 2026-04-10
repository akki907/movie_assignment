"""Tests for actor endpoints."""

import pytest
from httpx import AsyncClient


@pytest.mark.asyncio
async def test_list_actors(client: AsyncClient, seed_data: dict) -> None:
    """Actors list returns seeded actors."""
    response = await client.get("/api/v1/actors")
    assert response.status_code == 200
    assert len(response.json()) == 2


@pytest.mark.asyncio
async def test_get_actor_404(client: AsyncClient) -> None:
    """Unknown actor id returns 404."""
    response = await client.get("/api/v1/actors/99999")
    assert response.status_code == 404
