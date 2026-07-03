import uuid
from contextvars import ContextVar
from starlette.middleware.base import BaseHTTPMiddleware
from fastapi import Request
import structlog

request_id_context = ContextVar("request_id", default="")

class RequestIDMiddleware(BaseHTTPMiddleware):
    async def dispatch(self, request: Request, call_next):
        # Generate or get Request ID
        req_id = request.headers.get("X-Request-ID") or str(uuid.uuid4())
        request_id_context.set(req_id)
        
        # Bind request_id to structlog context
        structlog.contextvars.bind_contextvars(request_id=req_id)
        
        response = await call_next(request)
        
        # Add Request ID to response headers
        response.headers["X-Request-ID"] = req_id
        
        # Clear structlog context
        structlog.contextvars.clear_contextvars()
        
        return response
