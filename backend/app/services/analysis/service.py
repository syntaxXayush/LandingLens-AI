"""Analysis service — orchestrates the full analysis pipeline.

Owns all database transactions (commit/rollback).
No business logic in routers; it all lives here.
"""

import structlog
import uuid
from typing import Optional, List
from sqlalchemy.ext.asyncio import AsyncSession
from urllib.parse import urlparse
from datetime import timezone

from app.database.repositories.analysis import AnalysisRepository
from app.database.repositories.evidence import EvidenceRepository
from app.database.repositories.recommendation import RecommendationRepository
from app.database.repositories.experiment import ExperimentRepository
from app.database.repositories.history import HistoryRepository

from app.schemas.analysis import (
    AnalysisCreate, AnalysisCreateResponse, AnalysisRead,
    AnalysisListItem, AnalysisListResponse,
    ScoreBreakdown, EvidenceItem, RecommendationItem, ExperimentItem,
    LLMAnalysisResult
)
from app.core.exceptions import (
    AnalysisNotFoundError, InvalidUrlError, ValidationError, LandingLensError
)
from app.utils.ids import generate_public_id
from app.utils.time import utc_now
from app.services.scraper import FallbackScraper
from app.services.llm import get_llm_provider, LLMProviderError, LLMResponseValidationError

logger = structlog.get_logger(__name__)

# Maps frontend adType strings to display names for titles
AD_TYPE_DISPLAY = {
    "google": "Google Search",
    "facebook": "Meta Ads",
    "instagram": "Instagram",
    "linkedin": "LinkedIn Ads",
    "tiktok": "TikTok Ads",
    "x": "X Ads",
}

VALID_AD_TYPES = set(AD_TYPE_DISPLAY.keys())


from app.services.image_validator import AdImageInput

class AnalysisService:
    """Service layer for analysis CRUD and pipeline orchestration."""

    def __init__(self, session: AsyncSession):
        self.session = session
        self.analysis_repo = AnalysisRepository(session)
        self.evidence_repo = EvidenceRepository(session)
        self.recommendation_repo = RecommendationRepository(session)
        self.experiment_repo = ExperimentRepository(session)
        self.history_repo = HistoryRepository(session)

    async def create_analysis(self, payload: AnalysisCreate, validated_image: Optional[AdImageInput] = None) -> AnalysisCreateResponse:
        """Create a new analysis record and run the analysis pipeline."""
        logger.info("analysis.create.start", ad_type=payload.adType, url=payload.landingUrl)

        # Validate ad type
        if payload.adType not in VALID_AD_TYPES:
            raise ValidationError("adType", f"Must be one of: {', '.join(VALID_AD_TYPES)}")

        # Validate URL
        self._validate_url(payload.landingUrl)
        if payload.competitorUrl:
            self._validate_url(payload.competitorUrl)

        # Generate public ID and title
        public_id = generate_public_id("an")
        title = self._generate_title(payload.landingUrl, payload.adType)

        # Initial DB record
        analysis = await self.analysis_repo.create({
            "public_id": public_id,
            "status": "processing",
            "ad_type": payload.adType,
            "ad_copy": payload.adCopy,
            "landing_url": payload.landingUrl,
            "competitor_url": payload.competitorUrl,
            "screenshot": validated_image.filename if validated_image else None,
            "title": title,
        })
        await self.session.commit()

        # Run pipeline
        try:
            await self._run_analysis_pipeline(analysis, payload, validated_image)
        except Exception as e:
            logger.error("analysis.pipeline.failed", public_id=public_id, error=str(e))
            analysis.status = "failed"
            await self.session.commit()
            raise LandingLensError(f"Analysis failed: {str(e)}")

        return AnalysisCreateResponse(
            id=public_id,
            status="completed", # If we run it synchronously, it is done
            adType=payload.adType,
            adCopy=payload.adCopy,
            landingUrl=payload.landingUrl,
            competitorUrl=payload.competitorUrl,
            screenshot=validated_image.filename if validated_image else None,
        )
        
    async def _run_analysis_pipeline(self, analysis_db, payload: AnalysisCreate, validated_image: Optional[AdImageInput]):
        logger.info("pipeline.step.scrape")
        scraper = FallbackScraper()
        scraped_page = await scraper.scrape(payload.landingUrl)
        
        logger.info("scraper.success", method=scraped_page.method_used, length=scraped_page.content_length)

        # Call LLM
        logger.info("pipeline.step.llm")
        llm = get_llm_provider()
        llm_result = await llm.analyze(
            ad_type=payload.adType,
            ad_copy=payload.adCopy,
            scraped_data=scraped_page.model_dump(),
            screenshot=validated_image
        )

        # Bulk Persist
        logger.info("pipeline.step.persist")
        
        await self.analysis_repo.update(analysis_db, {
            "overall_score": llm_result.overall,
            "executive_summary": llm_result.executiveSummary,
            "scores_json": llm_result.scores.model_dump(),
            "strengths_json": [s.model_dump() for s in llm_result.strengths],
            "weaknesses_json": [w.model_dump() for w in llm_result.weaknesses],
            "opportunities_json": [o.model_dump() for o in llm_result.opportunities],
            "before_after_json": [b.model_dump() for b in llm_result.beforeAfter],
            "matrix_json": [m.model_dump() for m in llm_result.matrix],
            "sections_json": [s.model_dump() for s in llm_result.sections],
            "status": "completed",
            "completed_at": utc_now()
        })

        if llm_result.evidence:
            await self.evidence_repo.bulk_create([{
                "analysis_id": analysis_db.id,
                "public_id": generate_public_id("ev"),
                "priority": e.priority,
                "title": e.title,
                "problem": e.problem,
                "evidence": e.evidence,
                "impact": e.impact,
                "recommendation": e.recommendation,
                "confidence": e.confidence,
                "confidence_note": e.confidenceNote,
            } for e in llm_result.evidence])

        if llm_result.recommendations:
            await self.recommendation_repo.bulk_create([{
                "analysis_id": analysis_db.id,
                "public_id": generate_public_id("rec"),
                "problem": r.problem,
                "why": r.why,
                "fix": r.fix,
                "expected_lift": r.expectedLift,
                "confidence": r.confidence,
            } for r in llm_result.recommendations])

        if llm_result.experiments:
            await self.experiment_repo.bulk_create([{
                "analysis_id": analysis_db.id,
                "public_id": generate_public_id("exp"),
                "hypothesis": ex.hypothesis,
                "variation": ex.variation,
                "metric": ex.metric,
                "expected_lift": ex.expectedLift,
            } for ex in llm_result.experiments])

        ad_name = AD_TYPE_DISPLAY.get(payload.adType, payload.adType.title())
        await self.history_repo.add_activity(
            actor="AI Auditor",
            action="completed analysis for",
            target=f"{ad_name} Ad",
            icon="sparkles"
        )
        await self.session.commit()
        logger.info("pipeline.completed", analysis_id=analysis_db.public_id)

    async def get_analysis(self, public_id: str) -> AnalysisRead:
        """Get a full analysis by its public ID, including all related data."""
        logger.info("analysis.get.start", public_id=public_id)

        analysis = await self.analysis_repo.get_by_public_id(public_id)
        if not analysis:
            raise AnalysisNotFoundError(public_id)

        # Fetch related items
        evidence_rows = await self.evidence_repo.get_by_analysis_id(analysis.id)
        recommendation_rows = await self.recommendation_repo.get_by_analysis_id(analysis.id)
        experiment_rows = await self.experiment_repo.get_by_analysis_id(analysis.id)

        # Map DB rows to schema objects
        evidence = [
            EvidenceItem(
                id=e.public_id,
                priority=e.priority,
                title=e.title,
                problem=e.problem,
                evidence=e.evidence,
                impact=e.impact,
                recommendation=e.recommendation,
                confidence=e.confidence,
                confidenceNote=e.confidence_note,
            ) for e in evidence_rows
        ]

        recommendations = [
            RecommendationItem(
                id=r.public_id,
                problem=r.problem,
                why=r.why,
                fix=r.fix,
                expectedLift=r.expected_lift,
                confidence=r.confidence,
            ) for r in recommendation_rows
        ]

        experiments = [
            ExperimentItem(
                id=exp.public_id,
                hypothesis=exp.hypothesis,
                variation=exp.variation,
                metric=exp.metric,
                expectedLift=exp.expected_lift,
            ) for exp in experiment_rows
        ]

        logger.info("analysis.get.success", public_id=public_id)
        return AnalysisRead(
            id=analysis.public_id,
            createdAt=analysis.created_at.isoformat() if analysis.created_at else "",
            adType=analysis.ad_type,
            adCopy=analysis.ad_copy,
            landingUrl=analysis.landing_url,
            overall=analysis.overall_score or 0,
            executiveSummary=analysis.executive_summary or "",
            scores=ScoreBreakdown(**(analysis.scores_json or {})),
            strengths=analysis.strengths_json or [],
            weaknesses=analysis.weaknesses_json or [],
            opportunities=analysis.opportunities_json or [],
            beforeAfter=analysis.before_after_json or [],
            matrix=analysis.matrix_json or [],
            sections=analysis.sections_json or [],
            evidence=evidence,
            recommendations=recommendations,
            experiments=experiments,
            status=analysis.status,
        )

    async def list_analyses(
        self,
        query: Optional[str] = None,
        status: Optional[str] = None,
        page: int = 1,
        page_size: int = 8,
    ) -> AnalysisListResponse:
        """Get a paginated, filtered list of analyses."""
        logger.info("analysis.list.start", page=page, page_size=page_size)

        skip = (page - 1) * page_size
        rows, total = await self.analysis_repo.list_analyses(
            query=query, status=status, skip=skip, limit=page_size,
        )

        items = [
            AnalysisListItem(
                id=a.public_id,
                title=a.title or "",
                adType=a.ad_type,
                url=self._short_url(a.landing_url),
                status=a.status,
                score=a.overall_score,
                createdAt=a.created_at.isoformat() if a.created_at else "",
            ) for a in rows
        ]

        return AnalysisListResponse(
            rows=items,
            total=total,
            page=page,
            pageSize=page_size,
        )

    async def delete_analysis(self, public_id: str) -> None:
        """Delete an analysis and all its related data."""
        logger.info("analysis.delete.start", public_id=public_id)

        analysis = await self.analysis_repo.get_by_public_id(public_id)
        if not analysis:
            raise AnalysisNotFoundError(public_id)

        try:
            # Delete related items first
            await self.evidence_repo.delete_by_analysis_id(analysis.id)
            await self.recommendation_repo.delete_by_analysis_id(analysis.id)
            await self.experiment_repo.delete_by_analysis_id(analysis.id)
            await self.analysis_repo.delete(analysis)

            # Log activity
            await self.history_repo.add_activity(
                actor="You",
                action="deleted an analysis",
                target=analysis.title or public_id,
                icon="settings",
            )

            await self.session.commit()
            logger.info("analysis.delete.success", public_id=public_id)

        except Exception as e:
            await self.session.rollback()
            logger.error("analysis.delete.failed", error=str(e))
            raise

    async def regenerate_experiments(self, public_id: str) -> List[ExperimentItem]:
        """Regenerate experiments for an existing analysis."""
        logger.info("analysis.regenerate_experiments.start", public_id=public_id)

        analysis = await self.analysis_repo.get_by_public_id(public_id)
        if not analysis:
            raise AnalysisNotFoundError(public_id)

        try:
            await self.experiment_repo.delete_by_analysis_id(analysis.id)
            await self.session.commit()
            logger.info("analysis.regenerate_experiments.stub", public_id=public_id)
            return []
        except Exception as e:
            await self.session.rollback()
            logger.error("analysis.regenerate_experiments.failed", error=str(e))
            raise

    # ── Private helpers ─────────────────────────────────────────────

    def _validate_url(self, url: str) -> None:
        """Validate a URL is well-formed HTTP/HTTPS."""
        parsed = urlparse(url)
        if parsed.scheme not in ("http", "https"):
            raise InvalidUrlError(url, "Only HTTP/HTTPS URLs are allowed")
        if not parsed.netloc:
            raise InvalidUrlError(url, "Missing host")

    def _generate_title(self, landing_url: str, ad_type: str) -> str:
        """Generate a human-readable title from the URL and ad type."""
        parsed = urlparse(landing_url)
        domain = parsed.netloc.replace("www.", "")
        path = parsed.path.strip("/")
        platform = AD_TYPE_DISPLAY.get(ad_type, ad_type)

        if path:
            short_path = path.split("/")[-1].replace("-", " ").replace("_", " ").title()
            return f"{domain} — {short_path}"
        return f"{domain} — {platform} Ad"

    def _short_url(self, url: str) -> str:
        """Shorten a URL for display (e.g. 'acme.com/pricing')."""
        parsed = urlparse(url)
        domain = parsed.netloc.replace("www.", "")
        path = parsed.path.rstrip("/")
        return f"{domain}{path}" if path else domain
