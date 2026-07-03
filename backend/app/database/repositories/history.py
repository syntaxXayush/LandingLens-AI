"""History / Activity Log repository — CRUD for the activity_log table."""

from typing import List
from sqlalchemy import select, desc
from sqlalchemy.ext.asyncio import AsyncSession

from app.database.models.history import History
from app.database.repositories.base import BaseRepository


class HistoryRepository(BaseRepository[History]):

    def __init__(self, session: AsyncSession):
        super().__init__(History, session)

    async def add_activity(
        self,
        actor: str,
        action: str,
        target: str,
        icon: str,
    ) -> History:
        """Log an activity event. Does NOT commit."""
        return await self.create({
            "actor": actor,
            "action": action,
            "target": target,
            "icon": icon,
        })

    async def get_recent(self, limit: int = 20) -> List[History]:
        """Get the most recent activity entries."""
        result = await self.session.execute(
            select(History).order_by(desc(History.created_at)).limit(limit)
        )
        return list(result.scalars().all())
