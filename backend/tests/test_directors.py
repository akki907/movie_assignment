"""Tests for director endpoints."""

import pytest
from httpx import AsyncClient


@pytest.mark.asyncio
async def test_list_directors(client: AsyncClient, seed_data: dict) -> None:
    """Directors list includes seeded director."""
    response = await client.get("/api/v1/directors")
    assert response.status_code == 200
    assert len(response.json()) == 1
