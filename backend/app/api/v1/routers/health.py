from fastapi import APIRouter
from app.schemas.api import APIResponse, success_response
from app.schemas.health import HealthResponse

router = APIRouter(tags=["System"])

@router.get("/health", response_model=APIResponse[HealthResponse])
async def health_check():
    """Health check endpoint."""
    return success_response(
        HealthResponse(
            status="healthy",
            version="0.1.0",
            database="connected"
        )
    )
