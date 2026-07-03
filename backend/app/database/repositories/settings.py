"""Settings repository — CRUD for the settings table (single-row)."""

from typing import Optional
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.database.models.settings import Settings
from app.database.repositories.base import BaseRepository


class SettingsRepository(BaseRepository[Settings]):

    def __init__(self, session: AsyncSession):
        super().__init__(Settings, session)

    async def get_or_create(self) -> Settings:
        """Get the single settings row, creating it with defaults if absent."""
        result = await self.session.execute(select(Settings))
        settings = result.scalar_one_or_none()
        if settings is None:
            settings = await self.create({
                "workspace_name": "My Workspace",
                "api_key": "",
                "notifications_json": {
                    "weeklyDigest": True,
                    "productUpdates": True,
                },
            })
        return settings
