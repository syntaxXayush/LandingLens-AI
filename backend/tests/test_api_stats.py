import pytest
from httpx import AsyncClient, ASGITransport
from main import app

@pytest.mark.asyncio
async def test_get_stats_summary(db_session):
    async with AsyncClient(transport=ASGITransport(app=app), base_url="http://test") as ac:
        response = await ac.get("/api/v1/stats/summary")
    assert response.status_code == 200
    data = response.json()["data"]
    assert "totalAnalyses" in data
    assert "avgScore" in data

@pytest.mark.asyncio
async def test_get_stats_trends(db_session):
    async with AsyncClient(transport=ASGITransport(app=app), base_url="http://test") as ac:
        response = await ac.get("/api/v1/stats/trends")
    assert response.status_code == 200
    data = response.json()["data"]
    assert isinstance(data, list)

@pytest.mark.asyncio
async def test_get_stats_platforms(db_session):
    async with AsyncClient(transport=ASGITransport(app=app), base_url="http://test") as ac:
        response = await ac.get("/api/v1/stats/platforms")
    assert response.status_code == 200
    data = response.json()["data"]
    assert isinstance(data, list)

@pytest.mark.asyncio
async def test_get_stats_activity(db_session):
    async with AsyncClient(transport=ASGITransport(app=app), base_url="http://test") as ac:
        response = await ac.get("/api/v1/stats/activity")
    assert response.status_code == 200
    data = response.json()["data"]
    assert isinstance(data, list)
