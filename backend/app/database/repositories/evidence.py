"""Evidence repository — CRUD for the evidence_items table."""

from typing import List
from sqlalchemy import select, delete as sa_delete
from sqlalchemy.ext.asyncio import AsyncSession

from app.database.models.evidence import Evidence
from app.database.repositories.base import BaseRepository


class EvidenceRepository(BaseRepository[Evidence]):

    def __init__(self, session: AsyncSession):
        super().__init__(Evidence, session)

    async def get_by_analysis_id(self, analysis_id: int) -> List[Evidence]:
        """Get all evidence items for a given analysis."""
        result = await self.session.execute(
            select(Evidence).where(Evidence.analysis_id == analysis_id)
        )
        return list(result.scalars().all())

    async def delete_by_analysis_id(self, analysis_id: int) -> None:
        """Delete all evidence items for a given analysis. Does NOT commit."""
        await self.session.execute(
            sa_delete(Evidence).where(Evidence.analysis_id == analysis_id)
        )
        await self.session.flush()

    async def count_high_priority(self) -> int:
        """Count all high-priority evidence items across all analyses."""
        return await self.count(Evidence.priority == "high")

    async def count_high_priority_for_analysis(self, analysis_id: int) -> int:
        """Count high-priority evidence for a specific analysis."""
        return await self.count(
            Evidence.analysis_id == analysis_id,
            Evidence.priority == "high",
        )
