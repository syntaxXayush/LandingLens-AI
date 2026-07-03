"""Analysis repository — CRUD operations for the analyses table."""

from typing import Optional, List, Tuple
from sqlalchemy import select, func, or_, desc
from sqlalchemy.ext.asyncio import AsyncSession

from app.database.models.analysis import Analysis
from app.database.repositories.base import BaseRepository


class AnalysisRepository(BaseRepository[Analysis]):

    def __init__(self, session: AsyncSession):
        super().__init__(Analysis, session)

    async def get_by_public_id(self, public_id: str) -> Optional[Analysis]:
        """Look up an analysis by its public-facing ID (e.g. 'an_8f3a92')."""
        result = await self.session.execute(
            select(Analysis).where(Analysis.public_id == public_id)
        )
        return result.scalar_one_or_none()

    async def list_analyses(
        self,
        query: Optional[str] = None,
        status: Optional[str] = None,
        skip: int = 0,
        limit: int = 8,
    ) -> Tuple[List[Analysis], int]:
        """Return a filtered, paginated list of analyses and total count."""
        stmt = select(Analysis)
        count_stmt = select(func.count(Analysis.id))

        # Apply filters
        if status and status != "all":
            stmt = stmt.where(Analysis.status == status)
            count_stmt = count_stmt.where(Analysis.status == status)

        if query:
            like_pattern = f"%{query}%"
            filter_clause = or_(
                Analysis.title.ilike(like_pattern),
                Analysis.landing_url.ilike(like_pattern),
                Analysis.ad_copy.ilike(like_pattern),
            )
            stmt = stmt.where(filter_clause)
            count_stmt = count_stmt.where(filter_clause)

        # Get total count
        total_result = await self.session.execute(count_stmt)
        total = total_result.scalar_one()

        # Get rows
        stmt = stmt.order_by(desc(Analysis.created_at)).offset(skip).limit(limit)
        result = await self.session.execute(stmt)
        rows = list(result.scalars().all())

        return rows, total

    async def count_by_status(self, status: str) -> int:
        """Count analyses by status."""
        return await self.count(Analysis.status == status)

    async def count_by_ad_type(self, ad_type: str) -> int:
        """Count analyses by ad type."""
        return await self.count(Analysis.ad_type == ad_type)

    async def get_average_score(self) -> float:
        """Get the average overall score of completed analyses."""
        result = await self.session.execute(
            select(func.avg(Analysis.overall_score)).where(
                Analysis.status == "completed",
                Analysis.overall_score.isnot(None),
            )
        )
        return result.scalar_one() or 0.0

    async def get_completed_since(self, since_dt) -> List[Analysis]:
        """Get analyses completed since a given datetime."""
        result = await self.session.execute(
            select(Analysis)
            .where(Analysis.created_at >= since_dt, Analysis.status == "completed")
            .order_by(desc(Analysis.created_at))
        )
        return list(result.scalars().all())

    async def get_all_ad_type_counts(self) -> List[Tuple[str, int]]:
        """Get count of analyses grouped by ad_type."""
        result = await self.session.execute(
            select(Analysis.ad_type, func.count(Analysis.id))
            .group_by(Analysis.ad_type)
        )
        return list(result.all())
