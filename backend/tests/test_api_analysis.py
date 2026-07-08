import json
import pytest
from unittest.mock import patch, AsyncMock, MagicMock
from httpx import AsyncClient, ASGITransport
from main import app
from app.database.repositories.analysis import AnalysisRepository
from app.schemas.analysis import (
    LLMAnalysisResult, ScoreBreakdown, Strength, Weakness,
    Opportunity, EvidenceItem, RecommendationItem, ExperimentItem
)


def make_valid_llm_result():
    return LLMAnalysisResult(
        overall=80,
        executiveSummary="Good alignment.",
        scores=ScoreBreakdown(
            matchScore=80, trustScore=75, offerScore=80,
            messageConsistency=78, ctaConsistency=85,
            personaMatch=72, objectionHandling=68, visualHierarchy=88
        ),
        strengths=[Strength(id="s1", title="T", detail="D")],
        weaknesses=[Weakness(id="w1", title="T", detail="D")],
        opportunities=[
            Opportunity(id="o1", title="T", effort="Low", impact="I", confidence=80),
            Opportunity(id="o2", title="T2", effort="Medium", impact="I2", confidence=70),
            Opportunity(id="o3", title="T3", effort="Low", impact="I3", confidence=75),
            Opportunity(id="o4", title="T4", effort="Medium", impact="I4", confidence=65),
            Opportunity(id="o5", title="T5", effort="High", impact="I5", confidence=60),
        ],
        beforeAfter=[], matrix=[], sections=[],
        evidence=[EvidenceItem(
            id="ev1", priority="high", title="T", problem="P",
            evidence="E [source: ad]", impact="I", recommendation="R", confidence=90
        )],
        recommendations=[RecommendationItem(
            id="r1", problem="P", why="W", fix="F", expectedLift="+8%", confidence=85
        )],
        experiments=[ExperimentItem(
            id="ex1", hypothesis="H", variation="V", metric="CVR", expectedLift="+8%"
        )]
    )


@pytest.mark.asyncio
async def test_create_analysis_success(db_session):
    scrape_result = MagicMock()
    scrape_result.method_used = "httpx"
    scrape_result.content_length = 2000
    scrape_result.model_dump = MagicMock(return_value={"url": "https://example.com", "body_paragraphs": []})

    with patch("app.services.analysis.service.FallbackScraper") as MockScraper, \
         patch("app.services.analysis.service.get_llm_provider") as MockLLM:
        MockScraper.return_value.scrape = AsyncMock(return_value=scrape_result)
        MockLLM.return_value.analyze = AsyncMock(return_value=make_valid_llm_result())

        async with AsyncClient(transport=ASGITransport(app=app), base_url="http://test") as ac:
            response = await ac.post("/api/v1/analyses", data={
                "adType": "google",
                "adCopy": "A great test ad copy long enough.",
                "landingUrl": "https://example.com"
            })

    assert response.status_code == 201
    body = response.json()
    assert body["success"] is True
    assert body["data"]["id"].startswith("an_")
    assert body["data"]["adType"] == "google"

@pytest.mark.asyncio
async def test_create_analysis_invalid_url(db_session):
    async with AsyncClient(transport=ASGITransport(app=app), base_url="http://test") as ac:
        response = await ac.post("/api/v1/analyses", data={
            "adType": "google",
            "adCopy": "A great test ad copy.",
            "landingUrl": "not-a-url"
        })

    # The URL validation in service layer raises InvalidUrlError -> 400 Bad Request
    assert response.status_code == 400
    body = response.json()
    assert body["success"] is False
    assert "Only HTTP/HTTPS URLs are allowed" in body["error"]


@pytest.mark.asyncio
async def test_create_analysis_validation_error(db_session):
    async with AsyncClient(transport=ASGITransport(app=app), base_url="http://test") as ac:
        response = await ac.post("/api/v1/analyses", data={
            "adType": "unknown_type",
            "adCopy": "A great test ad copy.",
            "landingUrl": "https://example.com"
        })

    # adType validation in service -> ValidationError -> 422
    assert response.status_code == 422
    body = response.json()
    assert body["success"] is False
    assert "adType" in body["error"]

@pytest.mark.asyncio
async def test_get_analysis_not_found(db_session):
    async with AsyncClient(transport=ASGITransport(app=app), base_url="http://test") as ac:
        response = await ac.get("/api/v1/analyses/an_fakeid")
        
    assert response.status_code == 404
    body = response.json()
    assert body["success"] is False
    assert "not found" in body["error"]

@pytest.mark.asyncio
async def test_list_analyses(db_session):
    # Pre-seed
    repo = AnalysisRepository(db_session)
    await repo.create({
        "public_id": "an_list1",
        "ad_type": "google",
        "ad_copy": "Copy",
        "landing_url": "https://a.com",
        "status": "completed"
    })
    await db_session.commit()
    
    async with AsyncClient(transport=ASGITransport(app=app), base_url="http://test") as ac:
        response = await ac.get("/api/v1/analyses?status=completed")
        
    assert response.status_code == 200
    body = response.json()
    assert body["success"] is True
    assert len(body["data"]["rows"]) >= 1

@pytest.mark.asyncio
async def test_delete_analysis(db_session):
    repo = AnalysisRepository(db_session)
    analysis = await repo.create({
        "public_id": "an_delete_test",
        "ad_type": "google",
        "ad_copy": "Copy",
        "landing_url": "https://a.com"
    })
    await db_session.commit()
    
    async with AsyncClient(transport=ASGITransport(app=app), base_url="http://test") as ac:
        response = await ac.delete("/api/v1/analyses/an_delete_test")
        
    assert response.status_code == 204
    
    # Verify it's gone
    fetched = await repo.get_by_public_id("an_delete_test")
    assert fetched is None
