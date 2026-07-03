from fastapi import FastAPI, Request
from fastapi.responses import JSONResponse
import structlog
from app.core.exceptions import (
    LandingLensError,
    AnalysisNotFoundError,
    InvalidUrlError,
    DuplicateAnalysisError,
    ValidationError,
)

logger = structlog.get_logger(__name__)

def setup_exception_handlers(app: FastAPI):
    
    @app.exception_handler(AnalysisNotFoundError)
    async def not_found_handler(request: Request, exc: AnalysisNotFoundError):
        return JSONResponse(
            status_code=404,
            content={"success": False, "error": exc.message}
        )

    @app.exception_handler(InvalidUrlError)
    async def invalid_url_handler(request: Request, exc: InvalidUrlError):
        return JSONResponse(
            status_code=400,
            content={"success": False, "error": exc.message}
        )

    @app.exception_handler(ValidationError)
    async def validation_error_handler(request: Request, exc: ValidationError):
        return JSONResponse(
            status_code=422,
            content={"success": False, "error": exc.message}
        )

    @app.exception_handler(DuplicateAnalysisError)
    async def duplicate_analysis_handler(request: Request, exc: DuplicateAnalysisError):
        return JSONResponse(
            status_code=409,
            content={"success": False, "error": exc.message}
        )

    @app.exception_handler(LandingLensError)
    async def generic_domain_error_handler(request: Request, exc: LandingLensError):
        logger.warning("domain.error", error=exc.message)
        return JSONResponse(
            status_code=400,
            content={"success": False, "error": exc.message}
        )

    @app.exception_handler(Exception)
    async def generic_exception_handler(request: Request, exc: Exception):
        logger.exception("unhandled.exception", error=str(exc))
        return JSONResponse(
            status_code=500,
            content={"success": False, "error": "Internal Server Error"}
        )
