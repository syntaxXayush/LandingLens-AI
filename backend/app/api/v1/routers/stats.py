from fastapi import APIRouter, Depends
from typing import List
from app.dependencies.database import get_stats_service
from app.services.analysis.stats_service import StatsService
from app.schemas.api import APIResponse, success_response
from app.schemas.stats import (
    WorkspaceStats, TrendPoint, PlatformShare, ActivityItem
)

router = APIRouter(prefix="/stats", tags=["Stats"])

@router.get("/summary", response_model=APIResponse[WorkspaceStats])
async def get_summary(
    service: StatsService = Depends(get_stats_service),
):
    """Get high-level workspace stats."""
    result = await service.get_summary()
    return success_response(result)

@router.get("/trends", response_model=APIResponse[List[TrendPoint]])
async def get_trends(
    service: StatsService = Depends(get_stats_service),
):
    """Get 7-day trend data."""
    result = await service.get_trends()
    return success_response(result)

@router.get("/platforms", response_model=APIResponse[List[PlatformShare]])
async def get_platforms(
    service: StatsService = Depends(get_stats_service),
):
    """Get platform distribution data."""
    result = await service.get_platform_distribution()
    return success_response(result)

@router.get("/activity", response_model=APIResponse[List[ActivityItem]])
async def get_activity(
    service: StatsService = Depends(get_stats_service),
):
    """Get recent activity log."""
    result = await service.get_activity()
    return success_response(result)
