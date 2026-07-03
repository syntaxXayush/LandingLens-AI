"""Dependency injection factories for FastAPI."""

from typing import AsyncGenerator
from fastapi import Depends
from sqlalchemy.ext.asyncio import AsyncSession

from app.database.session import get_db
from app.services.analysis.service import AnalysisService
from app.services.analysis.stats_service import StatsService
from app.services.settings.service import SettingsService

def get_analysis_service(session: AsyncSession = Depends(get_db)) -> AnalysisService:
    """Dependency provider for AnalysisService."""
    return AnalysisService(session)

def get_stats_service(session: AsyncSession = Depends(get_db)) -> StatsService:
    """Dependency provider for StatsService."""
    return StatsService(session)

def get_settings_service(session: AsyncSession = Depends(get_db)) -> SettingsService:
    """Dependency provider for SettingsService."""
    return SettingsService(session)
