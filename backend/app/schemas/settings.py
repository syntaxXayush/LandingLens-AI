"""Settings-related Pydantic schemas.

Maps to:
- GET /api/settings   → SettingsRead
- PATCH /api/settings → SettingsUpdate / SettingsUpdateResponse
"""

from typing import Optional
from pydantic import BaseModel


class NotificationPreferences(BaseModel):
    weeklyDigest: bool = True
    productUpdates: bool = True


class SettingsRead(BaseModel):
    """Full settings response for GET /api/settings."""
    workspaceName: str = "My Workspace"
    apiKey: str = ""
    notifications: NotificationPreferences = NotificationPreferences()


class SettingsUpdate(BaseModel):
    """Partial patch for PATCH /api/settings."""
    workspaceName: Optional[str] = None
    notifications: Optional[NotificationPreferences] = None


class SettingsUpdateResponse(BaseModel):
    """Response after updating settings."""
    ok: bool = True
    patch: dict
