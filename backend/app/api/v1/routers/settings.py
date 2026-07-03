from fastapi import APIRouter, Depends
from app.dependencies.database import get_settings_service
from app.services.settings.service import SettingsService
from app.schemas.api import APIResponse, success_response
from app.schemas.settings import SettingsRead, SettingsUpdate, SettingsUpdateResponse

router = APIRouter(prefix="/settings", tags=["Settings"])

@router.get("", response_model=APIResponse[SettingsRead])
async def get_settings(
    service: SettingsService = Depends(get_settings_service),
):
    """Get workspace settings."""
    result = await service.get_settings()
    return success_response(result)

@router.patch("", response_model=APIResponse[SettingsUpdateResponse])
async def update_settings(
    patch: SettingsUpdate,
    service: SettingsService = Depends(get_settings_service),
):
    """Update workspace settings."""
    result = await service.update_settings(patch)
    return success_response(result)
