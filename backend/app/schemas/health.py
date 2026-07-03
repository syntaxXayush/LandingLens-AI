"""Health check schema."""

from pydantic import BaseModel


class HealthResponse(BaseModel):
    """Response model for the health check endpoint."""
    status: str
    version: str
    database: str
