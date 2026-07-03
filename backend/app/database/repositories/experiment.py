"""Experiment repository — CRUD for the experiments table."""

from typing import List
from sqlalchemy import select, delete as sa_delete
from sqlalchemy.ext.asyncio import AsyncSession

from app.database.models.experiment import Experiment
from app.database.repositories.base import BaseRepository


class ExperimentRepository(BaseRepository[Experiment]):

    def __init__(self, session: AsyncSession):
        super().__init__(Experiment, session)

    async def get_by_analysis_id(self, analysis_id: int) -> List[Experiment]:
        """Get all experiments for a given analysis."""
        result = await self.session.execute(
            select(Experiment).where(Experiment.analysis_id == analysis_id)
        )
        return list(result.scalars().all())

    async def delete_by_analysis_id(self, analysis_id: int) -> None:
        """Delete all experiments for a given analysis (for regeneration). Does NOT commit."""
        await self.session.execute(
            sa_delete(Experiment).where(Experiment.analysis_id == analysis_id)
        )
        await self.session.flush()
