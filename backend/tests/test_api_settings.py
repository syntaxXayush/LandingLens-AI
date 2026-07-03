import pytest
from httpx import AsyncClient, ASGITransport
from main import app

@pytest.mark.asyncio
async def test_settings_flow(db_session):
    async with AsyncClient(transport=ASGITransport(app=app), base_url="http://test") as ac:
        # Get initial
        res1 = await ac.get("/api/v1/settings")
        assert res1.status_code == 200
        data1 = res1.json()["data"]
        assert data1["workspaceName"] == "My Workspace"
        
        # Patch
        payload = {
            "workspaceName": "Acme Tested"
        }
        res2 = await ac.patch("/api/v1/settings", json=payload)
        assert res2.status_code == 200
        data2 = res2.json()["data"]
        assert data2["ok"] is True
        assert data2["patch"]["workspaceName"] == "Acme Tested"
        
        # Get final
        res3 = await ac.get("/api/v1/settings")
        assert res3.status_code == 200
        data3 = res3.json()["data"]
        assert data3["workspaceName"] == "Acme Tested"
