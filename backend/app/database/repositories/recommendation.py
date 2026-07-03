"""Recommendation repository — CRUD for the recommendations table."""

from typing import List
from sqlalchemy import select, delete as sa_delete
from sqlalchemy.ext.asyncio import AsyncSession

from app.database.models.recommendation import Recommendation
from app.database.repositories.base import BaseRepository


class RecommendationRepository(BaseRepository[Recommendation]):

    def __init__(self, session: AsyncSession):
        super().__init__(Recommendation, session)

    async def get_by_analysis_id(self, analysis_id: int) -> List[Recommendation]:
        """Get all recommendations for a given analysis."""
        result = await self.session.execute(
            select(Recommendation).where(Recommendation.analysis_id == analysis_id)
        )
        return list(result.scalars().all())

    async def delete_by_analysis_id(self, analysis_id: int) -> None:
        """Delete all recommendations for a given analysis. Does NOT commit."""
        await self.session.execute(
            sa_delete(Recommendation).where(Recommendation.analysis_id == analysis_id)
        )
        await self.session.flush()
