import sys
import asyncio

if sys.platform == "win32":
    asyncio.set_event_loop_policy(asyncio.WindowsProactorEventLoopPolicy())

from fastapi import FastAPI, APIRouter
from fastapi.middleware.cors import CORSMiddleware
from app.core.config import settings
from app.api.v1.routers import analysis_router, stats_router, settings_router, health_router
from app.api.v1.exceptions import setup_exception_handlers
from app.middleware.request_id import RequestIDMiddleware
from app.middleware.logging import RequestLoggingMiddleware
from app.core.logging import setup_logging

# Setup structlog
setup_logging()

app = FastAPI(
    title="LandingLens AI API",
    version="1.0.0",
    description="Production backend for LandingLens AI.",
)

# Middleware (Order matters: RequestID first, then Logging, then CORS)
app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.CORS_ORIGINS,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)
app.add_middleware(RequestLoggingMiddleware)
app.add_middleware(RequestIDMiddleware)

# Global Exception Handlers
setup_exception_handlers(app)

# API v1 Router
api_v1 = APIRouter(prefix="/api/v1")
api_v1.include_router(health_router)
api_v1.include_router(analysis_router)
api_v1.include_router(stats_router)
api_v1.include_router(settings_router)

app.include_router(api_v1)

@app.get("/")
def read_root():
    return {"message": "LandingLens AI API is running. Check /docs for documentation."}
