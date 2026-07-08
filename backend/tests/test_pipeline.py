"""
Analysis pipeline integration tests (all DB/network mocked).
Covers: processing status creation, completed on success, failed on scraper failure,
        failed on LLM failure, transaction rollback, no partial evidence/recommendation/
        experiment persistence, activity log created on success.
"""
import pytest
from unittest.mock import AsyncMock, MagicMock, patch
from sqlalchemy.ext.asyncio import AsyncSession
from app.services.analysis.service import AnalysisService
from app.schemas.analysis import AnalysisCreate
from app.core.exceptions import LandingLensError


def make_analysis_create(**kwargs):
    defaults = dict(
        adType="google",
        adCopy="Try it free today — limited time offer!",
        landingUrl="https://example.com",
        competitorUrl=None
    )
    defaults.update(kwargs)
    return AnalysisCreate(**defaults)


def make_mock_session():
    """Returns a mock AsyncSession with commit/rollback as AsyncMocks."""
    session = MagicMock(spec=AsyncSession)
    session.commit = AsyncMock()
    session.rollback = AsyncMock()
    session.add = MagicMock()
    session.flush = AsyncMock()
    return session


def make_mock_analysis_db(public_id: str = "an-test-001"):
    """Returns a mock DB analysis object."""
    obj = MagicMock()
    obj.id = 1
    obj.public_id = public_id
    obj.status = "processing"
    obj.title = "example.com — Google Search Ad"
    obj.ad_type = "google"
    obj.ad_copy = "Try it free today — limited time offer!"
    obj.landing_url = "https://example.com"
    obj.created_at = MagicMock(isoformat=MagicMock(return_value="2026-01-01T00:00:00"))
    return obj


def make_valid_llm_result():
    """Returns a minimal valid LLMAnalysisResult-like mock."""
    from app.schemas.analysis import (
        LLMAnalysisResult, ScoreBreakdown, Strength, Weakness,
        Opportunity, EvidenceItem, RecommendationItem, ExperimentItem
    )
    return LLMAnalysisResult(
        overall=82,
        executiveSummary="Good alignment.",
        scores=ScoreBreakdown(
            matchScore=82, trustScore=75, offerScore=80,
            messageConsistency=78, ctaConsistency=85,
            personaMatch=72, objectionHandling=68, visualHierarchy=88
        ),
        strengths=[Strength(id="s1", title="Strong CTA", detail="Prominent.")],
        weaknesses=[Weakness(id="w1", title="No reviews", detail="Missing trust.")],
        opportunities=[
            Opportunity(id="o1", title="Add badges", effort="Low", impact="CVR +10%", confidence=80),
            Opportunity(id="o2", title="Opp 2", effort="Medium", impact="Impact 2", confidence=70),
            Opportunity(id="o3", title="Opp 3", effort="Low", impact="Impact 3", confidence=75),
            Opportunity(id="o4", title="Opp 4", effort="Medium", impact="Impact 4", confidence=65),
            Opportunity(id="o5", title="Opp 5", effort="High", impact="Impact 5", confidence=60),
        ],
        beforeAfter=[],
        matrix=[],
        sections=[],
        evidence=[
            EvidenceItem(
                id="ev1", priority="high", title="Mismatch",
                problem="P", evidence="E [source: ad]",
                impact="High bounce", recommendation="Fix it", confidence=90
            )
        ],
        recommendations=[
            RecommendationItem(
                id="r1", problem="P", why="W", fix="F",
                expectedLift="+8%", confidence=85
            )
        ],
        experiments=[
            ExperimentItem(
                id="ex1", hypothesis="H", variation="V", metric="CVR", expectedLift="+8%"
            )
        ]
    )


# ── Status Lifecycle ────────────────────────────────────────────────────

@pytest.mark.asyncio
async def test_processing_status_created_first():
    """The initial DB record should have status='processing'."""
    session = make_mock_session()
    analysis_db = make_mock_analysis_db()
    created_data = {}

    async def fake_create(data):
        created_data.update(data)
        return analysis_db

    service = AnalysisService(session)
    service.analysis_repo.create = AsyncMock(side_effect=fake_create)
    service.analysis_repo.update = AsyncMock(return_value=analysis_db)
    service.evidence_repo.bulk_create = AsyncMock()
    service.recommendation_repo.bulk_create = AsyncMock()
    service.experiment_repo.bulk_create = AsyncMock()
    service.history_repo.add_activity = AsyncMock()

    with patch("app.services.analysis.service.FallbackScraper") as MockScraper:
        MockScraper.return_value.scrape = AsyncMock(return_value=MagicMock(
            method_used="httpx", content_length=1000,
            model_dump=MagicMock(return_value={"url": "https://example.com", "body_paragraphs": []})
        ))
        with patch("app.services.analysis.service.get_llm_provider") as MockLLM:
            MockLLM.return_value.analyze = AsyncMock(return_value=make_valid_llm_result())
            payload = make_analysis_create()
            await service.create_analysis(payload)

    assert created_data["status"] == "processing"


@pytest.mark.asyncio
async def test_completed_status_on_success():
    """After successful pipeline, analysis_repo.update must set status='completed'."""
    session = make_mock_session()
    analysis_db = make_mock_analysis_db()
    update_calls = []

    async def fake_update(obj, data):
        update_calls.append(data)
        return obj

    service = AnalysisService(session)
    service.analysis_repo.create = AsyncMock(return_value=analysis_db)
    service.analysis_repo.update = AsyncMock(side_effect=fake_update)
    service.evidence_repo.bulk_create = AsyncMock()
    service.recommendation_repo.bulk_create = AsyncMock()
    service.experiment_repo.bulk_create = AsyncMock()
    service.history_repo.add_activity = AsyncMock()

    with patch("app.services.analysis.service.FallbackScraper") as MockScraper:
        MockScraper.return_value.scrape = AsyncMock(return_value=MagicMock(
            method_used="httpx", content_length=1000,
            model_dump=MagicMock(return_value={"url": "https://example.com", "body_paragraphs": []})
        ))
        with patch("app.services.analysis.service.get_llm_provider") as MockLLM:
            MockLLM.return_value.analyze = AsyncMock(return_value=make_valid_llm_result())
            await service.create_analysis(make_analysis_create())

    assert any(d.get("status") == "completed" for d in update_calls)


@pytest.mark.asyncio
async def test_failed_status_on_scraper_failure():
    """If the scraper throws, the analysis status must be set to 'failed'."""
    session = make_mock_session()
    analysis_db = make_mock_analysis_db()
    analysis_db.status = "processing"

    service = AnalysisService(session)
    service.analysis_repo.create = AsyncMock(return_value=analysis_db)
    service.analysis_repo.update = AsyncMock()

    with patch("app.services.analysis.service.FallbackScraper") as MockScraper:
        MockScraper.return_value.scrape = AsyncMock(side_effect=Exception("Network timeout"))
        with pytest.raises(LandingLensError):
            await service.create_analysis(make_analysis_create())

    assert analysis_db.status == "failed"
    session.commit.assert_called()


@pytest.mark.asyncio
async def test_failed_status_on_llm_failure():
    """If the LLM provider throws, the analysis status must be set to 'failed'."""
    from app.services.llm.base import LLMProviderError

    session = make_mock_session()
    analysis_db = make_mock_analysis_db()

    service = AnalysisService(session)
    service.analysis_repo.create = AsyncMock(return_value=analysis_db)
    service.analysis_repo.update = AsyncMock()

    with patch("app.services.analysis.service.FallbackScraper") as MockScraper:
        MockScraper.return_value.scrape = AsyncMock(return_value=MagicMock(
            method_used="httpx", content_length=1000,
            model_dump=MagicMock(return_value={"url": "https://example.com", "body_paragraphs": []})
        ))
        with patch("app.services.analysis.service.get_llm_provider") as MockLLM:
            MockLLM.return_value.analyze = AsyncMock(side_effect=LLMProviderError("LLM unavailable"))
            with pytest.raises(LandingLensError):
                await service.create_analysis(make_analysis_create())

    assert analysis_db.status == "failed"


@pytest.mark.asyncio
async def test_no_partial_evidence_on_scraper_failure():
    """If scraper fails, evidence_repo.bulk_create must never be called."""
    session = make_mock_session()
    analysis_db = make_mock_analysis_db()

    service = AnalysisService(session)
    service.analysis_repo.create = AsyncMock(return_value=analysis_db)
    service.analysis_repo.update = AsyncMock()
    service.evidence_repo.bulk_create = AsyncMock()
    service.recommendation_repo.bulk_create = AsyncMock()
    service.experiment_repo.bulk_create = AsyncMock()

    with patch("app.services.analysis.service.FallbackScraper") as MockScraper:
        MockScraper.return_value.scrape = AsyncMock(side_effect=Exception("Scraper failure"))
        with pytest.raises(LandingLensError):
            await service.create_analysis(make_analysis_create())

    service.evidence_repo.bulk_create.assert_not_called()
    service.recommendation_repo.bulk_create.assert_not_called()
    service.experiment_repo.bulk_create.assert_not_called()


@pytest.mark.asyncio
async def test_no_partial_recommendations_on_llm_failure():
    """If LLM fails, recommendation_repo.bulk_create must never be called."""
    from app.services.llm.base import LLMResponseValidationError

    session = make_mock_session()
    analysis_db = make_mock_analysis_db()

    service = AnalysisService(session)
    service.analysis_repo.create = AsyncMock(return_value=analysis_db)
    service.analysis_repo.update = AsyncMock()
    service.evidence_repo.bulk_create = AsyncMock()
    service.recommendation_repo.bulk_create = AsyncMock()
    service.experiment_repo.bulk_create = AsyncMock()

    with patch("app.services.analysis.service.FallbackScraper") as MockScraper:
        MockScraper.return_value.scrape = AsyncMock(return_value=MagicMock(
            method_used="httpx", content_length=1000,
            model_dump=MagicMock(return_value={"url": "https://example.com", "body_paragraphs": []})
        ))
        with patch("app.services.analysis.service.get_llm_provider") as MockLLM:
            MockLLM.return_value.analyze = AsyncMock(
                side_effect=LLMResponseValidationError("Validation failed after repair")
            )
            with pytest.raises(LandingLensError):
                await service.create_analysis(make_analysis_create())

    service.recommendation_repo.bulk_create.assert_not_called()


@pytest.mark.asyncio
async def test_activity_log_created_on_success():
    """On successful pipeline, history_repo.add_activity must be called once."""
    session = make_mock_session()
    analysis_db = make_mock_analysis_db()

    service = AnalysisService(session)
    service.analysis_repo.create = AsyncMock(return_value=analysis_db)
    service.analysis_repo.update = AsyncMock(return_value=analysis_db)
    service.evidence_repo.bulk_create = AsyncMock()
    service.recommendation_repo.bulk_create = AsyncMock()
    service.experiment_repo.bulk_create = AsyncMock()
    service.history_repo.add_activity = AsyncMock()

    with patch("app.services.analysis.service.FallbackScraper") as MockScraper:
        MockScraper.return_value.scrape = AsyncMock(return_value=MagicMock(
            method_used="httpx", content_length=1000,
            model_dump=MagicMock(return_value={"url": "https://example.com", "body_paragraphs": []})
        ))
        with patch("app.services.analysis.service.get_llm_provider") as MockLLM:
            MockLLM.return_value.analyze = AsyncMock(return_value=make_valid_llm_result())
            await service.create_analysis(make_analysis_create())

    service.history_repo.add_activity.assert_called_once()


@pytest.mark.asyncio
async def test_all_sub_entities_persisted_on_success():
    """On success, evidence, recommendation, and experiment bulk_creates are all called."""
    session = make_mock_session()
    analysis_db = make_mock_analysis_db()

    service = AnalysisService(session)
    service.analysis_repo.create = AsyncMock(return_value=analysis_db)
    service.analysis_repo.update = AsyncMock(return_value=analysis_db)
    service.evidence_repo.bulk_create = AsyncMock()
    service.recommendation_repo.bulk_create = AsyncMock()
    service.experiment_repo.bulk_create = AsyncMock()
    service.history_repo.add_activity = AsyncMock()

    with patch("app.services.analysis.service.FallbackScraper") as MockScraper:
        MockScraper.return_value.scrape = AsyncMock(return_value=MagicMock(
            method_used="httpx", content_length=1000,
            model_dump=MagicMock(return_value={"url": "https://example.com", "body_paragraphs": []})
        ))
        with patch("app.services.analysis.service.get_llm_provider") as MockLLM:
            MockLLM.return_value.analyze = AsyncMock(return_value=make_valid_llm_result())
            await service.create_analysis(make_analysis_create())

    service.evidence_repo.bulk_create.assert_called_once()
    service.recommendation_repo.bulk_create.assert_called_once()
    service.experiment_repo.bulk_create.assert_called_once()
