import pytest
from httpx import AsyncClient, ASGITransport
from main import app
from fastapi import Request

@pytest.mark.asyncio
async def test_request_id_injected():
    async with AsyncClient(transport=ASGITransport(app=app), base_url="http://test") as ac:
        response = await ac.get("/api/v1/health")
    
    assert response.status_code == 200
    assert "X-Request-ID" in response.headers
    assert len(response.headers["X-Request-ID"]) > 0

@pytest.mark.asyncio
async def test_request_id_preserved():
    test_id = "my-custom-test-id-123"
    async with AsyncClient(transport=ASGITransport(app=app), base_url="http://test") as ac:
        response = await ac.get("/api/v1/health", headers={"X-Request-ID": test_id})
    
    assert response.status_code == 200
    assert response.headers["X-Request-ID"] == test_id
