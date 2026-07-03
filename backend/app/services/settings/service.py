"""Settings service — manages workspace configuration."""

import structlog
from sqlalchemy.ext.asyncio import AsyncSession

from app.database.repositories.settings import SettingsRepository
from app.database.repositories.history import HistoryRepository
from app.schemas.settings import SettingsRead, SettingsUpdate, SettingsUpdateResponse, NotificationPreferences

logger = structlog.get_logger(__name__)


class SettingsService:
    """Service layer for workspace settings."""

    def __init__(self, session: AsyncSession):
        self.session = session
        self.settings_repo = SettingsRepository(session)
        self.history_repo = HistoryRepository(session)

    async def get_settings(self) -> SettingsRead:
        """Get the current workspace settings."""
        logger.info("settings.get.start")
        settings = await self.settings_repo.get_or_create()

        # Ensure we always commit the 'create' if it happened
        await self.session.commit()

        return SettingsRead(
            workspaceName=settings.workspace_name,
            apiKey=settings.api_key or "",
            notifications=NotificationPreferences(**(settings.notifications_json or {})),
        )

    async def update_settings(self, patch: SettingsUpdate) -> SettingsUpdateResponse:
        """Update workspace settings with partial patch."""
        logger.info("settings.update.start")
        settings = await self.settings_repo.get_or_create()

        try:
            update_data = {}
            if patch.workspaceName is not None:
                update_data["workspace_name"] = patch.workspaceName
            if patch.notifications is not None:
                update_data["notifications_json"] = patch.notifications.model_dump()

            if update_data:
                await self.settings_repo.update(settings, update_data)

                # Log activity
                await self.history_repo.add_activity(
                    actor="You",
                    action="updated workspace settings",
                    target="",
                    icon="settings",
                )

            await self.session.commit()
            logger.info("settings.update.success")

            return SettingsUpdateResponse(
                ok=True,
                patch=patch.model_dump(exclude_unset=True)
            )

        except Exception as e:
            await self.session.rollback()
            logger.error("settings.update.failed", error=str(e))
            raise
