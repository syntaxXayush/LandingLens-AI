from .analysis import router as analysis_router
from .stats import router as stats_router
from .settings import router as settings_router
from .health import router as health_router

__all__ = ["analysis_router", "stats_router", "settings_router", "health_router"]
