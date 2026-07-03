"""Stats-related Pydantic schemas.

Maps to:
- GET /api/stats/summary  → WorkspaceStats
- GET /api/stats/trends   → list[TrendPoint]
- GET /api/stats/platforms → list[PlatformShare]
- GET /api/stats/activity  → list[ActivityItem]
"""

from typing import Optional
from pydantic import BaseModel


class WeeklyDelta(BaseModel):
    totalAnalyses: int = 0
    avgScore: int = 0
    highPriorityIssues: int = 0
    expectedLift: int = 0


class WorkspaceStats(BaseModel):
    totalAnalyses: int = 0
    avgScore: int = 0
    highPriorityIssues: int = 0
    expectedLift: int = 0
    weeklyDelta: WeeklyDelta = WeeklyDelta()


class TrendPoint(BaseModel):
    day: str            # formatted label e.g. "Jun 12"
    analyses: int       # count of analyses that day
    score: int          # average score that day


class PlatformShare(BaseModel):
    name: str           # e.g. 'Google', 'Meta'
    value: int          # count
    fill: str           # CSS color string


class ActivityItem(BaseModel):
    id: str
    actor: str
    action: str
    target: str
    time: str           # human-relative e.g. '12m ago'
    icon: str           # 'check' | 'beaker' | 'sparkles' | 'settings' | 'download'
