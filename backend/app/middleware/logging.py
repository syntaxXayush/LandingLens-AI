import time
import structlog
from starlette.middleware.base import BaseHTTPMiddleware
from fastapi import Request

logger = structlog.get_logger(__name__)

class RequestLoggingMiddleware(BaseHTTPMiddleware):
    async def dispatch(self, request: Request, call_next):
        start_time = time.perf_counter()
        
        # We don't want to log readiness/health checks too noisily in production
        path = request.url.path
        is_health = path == "/api/v1/health"
        
        if not is_health:
            logger.info(
                "http.request.start",
                method=request.method,
                path=path,
            )
            
        try:
            response = await call_next(request)
            process_time_ms = (time.perf_counter() - start_time) * 1000
            
            if not is_health or response.status_code != 200:
                logger.info(
                    "http.request.complete",
                    method=request.method,
                    path=path,
                    status=response.status_code,
                    duration_ms=round(process_time_ms, 2)
                )
            
            return response
            
        except Exception as e:
            process_time_ms = (time.perf_counter() - start_time) * 1000
            logger.error(
                "http.request.failed",
                method=request.method,
                path=path,
                error=str(e),
                duration_ms=round(process_time_ms, 2)
            )
            raise
