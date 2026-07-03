from typing import Generic, TypeVar, Optional, Any
from pydantic import BaseModel

T = TypeVar("T")

class APIResponse(BaseModel, Generic[T]):
    """Standardized API response wrapper."""
    success: bool
    data: Optional[T] = None
    error: Optional[str] = None

def success_response(data: Any) -> APIResponse:
    """Helper to return a successful response."""
    return APIResponse(success=True, data=data)

def error_response(message: str) -> APIResponse:
    """Helper to return an error response."""
    return APIResponse(success=False, error=message)
