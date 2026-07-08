import pytest
from unittest.mock import patch, AsyncMock, MagicMock
from app.services.analysis.service import AnalysisService
from app.services.settings.service import SettingsService
from app.schemas.analysis import AnalysisCreate, LLMAnalysisResult, ScoreBreakdown, Strength, Weakness, Opportunity, EvidenceItem, RecommendationItem, ExperimentItem
from app.schemas.settings import SettingsUpdate, NotificationPreferences
from app.core.exceptions import ValidationError, AnalysisNotFoundError


def _valid_llm():
    return LLMAnalysisResult(
        overall=80, executiveSummary="Good.",
        scores=ScoreBreakdown(matchScore=80, trustScore=75, offerScore=80,
                              messageConsistency=78, ctaConsistency=85,
                              personaMatch=72, objectionHandling=68, visualHierarchy=88),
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
        evidence=[EvidenceItem(id="ev1", priority="high", title="T", problem="P",
                               evidence="E [source: ad]", impact="I", recommendation="R", confidence=90)],
        recommendations=[RecommendationItem(id="r1", problem="P", why="W", fix="F",
                                            expectedLift="+8%", confidence=85)],
        experiments=[ExperimentItem(id="ex1", hypothesis="H", variation="V",
                                    metric="CVR", expectedLift="+8%")]
    )


@pytest.mark.asyncio
async def test_analysis_service_create(db_session):
    service = AnalysisService(db_session)
    
    scrape_mock = MagicMock()
    scrape_mock.method_used = "httpx"
    scrape_mock.content_length = 2000
    scrape_mock.model_dump = MagicMock(return_value={"url": "https://example.com", "body_paragraphs": []})
    
    payload = AnalysisCreate(
        adType="google",
        adCopy="Buy our amazing product today!",
        landingUrl="https://example.com/buy"
    )
    
    with patch("app.services.analysis.service.FallbackScraper") as MockScraper, \
         patch("app.services.analysis.service.get_llm_provider") as MockLLM:
        MockScraper.return_value.scrape = AsyncMock(return_value=scrape_mock)
        MockLLM.return_value.analyze = AsyncMock(return_value=_valid_llm())
        response = await service.create_analysis(payload)
    
    assert response.id.startswith("an_")
    assert response.status == "completed"
    assert response.adType == "google"

@pytest.mark.asyncio
async def test_analysis_service_create_invalid_url(db_session):
    service = AnalysisService(db_session)
    
    payload = AnalysisCreate(
        adType="google",
        adCopy="Buy our amazing product today!",
        landingUrl="not-a-url"
    )
    
    with pytest.raises(Exception):
        await service.create_analysis(payload)

@pytest.mark.asyncio
async def test_analysis_service_get_not_found(db_session):
    service = AnalysisService(db_session)
    with pytest.raises(AnalysisNotFoundError):
        await service.get_analysis("an_fake")

@pytest.mark.asyncio
async def test_settings_service_update(db_session):
    service = SettingsService(db_session)
    
    # Read initial
    settings = await service.get_settings()
    assert settings.workspaceName == "My Workspace"
    
    # Update
    patch = SettingsUpdate(
        workspaceName="Acme Corp",
        notifications=NotificationPreferences(weeklyDigest=False, productUpdates=True)
    )
    response = await service.update_settings(patch)
    
    assert response.ok is True
    
    # Read back
    settings_new = await service.get_settings()
    assert settings_new.workspaceName == "Acme Corp"
    assert settings_new.notifications.weeklyDigest is False
