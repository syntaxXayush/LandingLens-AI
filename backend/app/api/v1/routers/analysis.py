from fastapi import APIRouter, Depends, status, Form, File, UploadFile
from app.dependencies.database import get_analysis_service
from app.services.analysis.service import AnalysisService
from app.services.image_validator import process_screenshot_upload, AdImageInput
from app.schemas.api import APIResponse, success_response
from app.schemas.analysis import (
    AnalysisCreate, AnalysisCreateResponse, AnalysisRead,
    AnalysisListResponse, ExperimentItem
)
from app.core.exceptions import ValidationError
from typing import List, Optional

router = APIRouter(prefix="/analyses", tags=["Analyses"])

@router.post("", response_model=APIResponse[AnalysisCreateResponse], status_code=status.HTTP_201_CREATED)
async def create_analysis(
    adType: str = Form(...),
    landingUrl: str = Form(...),
    adCopy: Optional[str] = Form(None),
    competitorUrl: Optional[str] = Form(None),
    screenshot: Optional[UploadFile] = File(None),
    service: AnalysisService = Depends(get_analysis_service),
):
    """Start a new analysis."""
    if not adCopy and not screenshot:
        raise ValidationError("adCopy", "At least one of adCopy or screenshot must be provided.")
        
    validated_image = await process_screenshot_upload(screenshot)
    
    payload = AnalysisCreate(
        adType=adType,
        adCopy=adCopy,
        landingUrl=landingUrl,
        competitorUrl=competitorUrl
    )
    result = await service.create_analysis(payload, validated_image)
    return success_response(result)

@router.get("", response_model=APIResponse[AnalysisListResponse])
async def list_analyses(
    query: Optional[str] = None,
    status: Optional[str] = None,
    page: int = 1,
    pageSize: int = 8,
    service: AnalysisService = Depends(get_analysis_service),
):
    """List analyses with pagination and filtering."""
    result = await service.list_analyses(query=query, status=status, page=page, page_size=pageSize)
    return success_response(result)

@router.get("/{id}", response_model=APIResponse[AnalysisRead])
async def get_analysis(
    id: str,
    service: AnalysisService = Depends(get_analysis_service),
):
    """Get a full analysis by ID."""
    result = await service.get_analysis(id)
    return success_response(result)

@router.delete("/{id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_analysis(
    id: str,
    service: AnalysisService = Depends(get_analysis_service),
):
    """Delete an analysis."""
    await service.delete_analysis(id)
    return None

@router.post("/{id}/experiments", response_model=APIResponse[List[ExperimentItem]])
async def regenerate_experiments(
    id: str,
    service: AnalysisService = Depends(get_analysis_service),
):
    """Regenerate A/B test experiments for an analysis."""
    result = await service.regenerate_experiments(id)
    return success_response(result)

@router.get("/{id}/export", response_model=APIResponse[dict])
async def export_analysis(
    id: str,
):
    """Stub for PDF export functionality."""
    return success_response({"downloadUrl": f"https://example.com/exports/{id}.pdf"})
