"""Common schemas shared across the application."""

from typing import Generic, TypeVar, Optional, List
from pydantic import BaseModel, Field

T = TypeVar("T")


class ErrorResponse(BaseModel):
    """Standard error response matching frontend's error interceptor."""
    error: str


class PaginationParams(BaseModel):
    """Query parameters for paginated list endpoints."""
    query: Optional[str] = None
    status: Optional[str] = None
    page: int = Field(default=1, ge=1)
    pageSize: int = Field(default=8, ge=1, le=100)


class PaginatedResponse(BaseModel, Generic[T]):
    """Generic paginated response wrapper."""
    rows: List[T]
    total: int
    page: int
    pageSize: int
