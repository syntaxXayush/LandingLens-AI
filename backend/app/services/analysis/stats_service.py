"""Stats service — aggregates data for the dashboard.

Aggregates data across repositories to build the WorkspaceStats,
TrendPoints, and PlatformShares.
"""

import structlog
from datetime import timedelta
from sqlalchemy.ext.asyncio import AsyncSession

from app.database.repositories.analysis import AnalysisRepository
from app.database.repositories.history import HistoryRepository
from app.database.repositories.evidence import EvidenceRepository
from app.schemas.stats import (
    WorkspaceStats, WeeklyDelta, TrendPoint, PlatformShare, ActivityItem,
)
from app.utils.time import utc_now
from app.services.analysis.service import AD_TYPE_DISPLAY

logger = structlog.get_logger(__name__)

# Colors for the platform pie chart
COLORS = ['#3b82f6', '#8b5cf6', '#ec4899', '#10b981', '#f59e0b', '#64748b']


class StatsService:
    """Service layer for dashboard statistics."""

    def __init__(self, session: AsyncSession):
        self.session = session
        self.analysis_repo = AnalysisRepository(session)
        self.history_repo = HistoryRepository(session)
        self.evidence_repo = EvidenceRepository(session)

    async def get_summary(self) -> WorkspaceStats:
        """Get the top-level workspace stats."""
        logger.info("stats.summary.start")

        total = await self.analysis_repo.count()
        avg_score = await self.analysis_repo.get_average_score()
        high_priority = await self.evidence_repo.count_high_priority()

        # Build stub for expected lift since we don't calculate it fully yet
        expected_lift = 24 if total > 0 else 0

        # Build stub deltas (in a real app, query previous week vs current week)
        delta = WeeklyDelta(
            totalAnalyses=min(total, 12),
            avgScore=5,
            highPriorityIssues=-2,
            expectedLift=4,
        )

        return WorkspaceStats(
            totalAnalyses=total,
            avgScore=int(round(avg_score)),
            highPriorityIssues=high_priority,
            expectedLift=expected_lift,
            weeklyDelta=delta,
        )

    async def get_trends(self) -> list[TrendPoint]:
        """Get the 7-day trend data."""
        logger.info("stats.trends.start")

        now = utc_now()
        start_dt = now - timedelta(days=6)

        # Get analyses from last 7 days
        recent_analyses = await self.analysis_repo.get_completed_since(start_dt)

        # Group by day
        day_map = {}
        for i in range(7):
            d = (start_dt + timedelta(days=i)).strftime("%b %d")
            day_map[d] = {"analyses": 0, "score_sum": 0}

        for a in recent_analyses:
            d = a.created_at.strftime("%b %d")
            if d in day_map:
                day_map[d]["analyses"] += 1
                if a.overall_score is not None:
                    day_map[d]["score_sum"] += a.overall_score

        trends = []
        for day, data in day_map.items():
            count = data["analyses"]
            score = int(round(data["score_sum"] / count)) if count > 0 else 0
            trends.append(TrendPoint(day=day, analyses=count, score=score))

        return trends

    async def get_platform_distribution(self) -> list[PlatformShare]:
        """Get the ad platform distribution for the pie chart."""
        logger.info("stats.platforms.start")

        counts = await self.analysis_repo.get_all_ad_type_counts()

        shares = []
        for i, (ad_type, count) in enumerate(counts):
            if count == 0:
                continue
            color = COLORS[i % len(COLORS)]
            name = AD_TYPE_DISPLAY.get(ad_type, ad_type.title())
            shares.append(PlatformShare(name=name, value=count, fill=color))

        return shares

    async def get_activity(self) -> list[ActivityItem]:
        """Get recent activity log."""
        logger.info("stats.activity.start")

        history_rows = await self.history_repo.get_recent(limit=20)

        now = utc_now()
        items = []
        for h in history_rows:
            # Simple human-readable time diff
            created_at = h.created_at
            if created_at.tzinfo is None:
                from datetime import timezone
                created_at = created_at.replace(tzinfo=timezone.utc)
            diff = now - created_at
            if diff.total_seconds() < 60:
                time_str = "just now"
            elif diff.total_seconds() < 3600:
                mins = int(diff.total_seconds() / 60)
                time_str = f"{mins}m ago"
            elif diff.total_seconds() < 86400:
                hours = int(diff.total_seconds() / 3600)
                time_str = f"{hours}h ago"
            else:
                days = int(diff.total_seconds() / 86400)
                time_str = f"{days}d ago"

            items.append(ActivityItem(
                id=str(h.id),
                actor=h.actor,
                action=h.action,
                target=h.target,
                time=time_str,
                icon=h.icon,
            ))

        return items
