"""Analysis-related Pydantic schemas.

Maps exactly to the frontend's API contract:
- AnalysisCreate  → POST /api/analyses request body
- AnalysisRead    → GET /api/analyses/:id response
- AnalysisListItem → rows inside GET /api/analyses list response
"""

from typing import Optional, List, Literal
from pydantic import BaseModel, Field
from datetime import datetime


# ── Sub-models ──────────────────────────────────────────────────────

class ScoreBreakdown(BaseModel):
    """8-axis scoring object consumed by ConversionScorecard and RadarScoreChart."""
    matchScore: int = Field(0, ge=0, le=100)
    trustScore: int = Field(0, ge=0, le=100)
    offerScore: int = Field(0, ge=0, le=100)
    messageConsistency: int = Field(0, ge=0, le=100)
    ctaConsistency: int = Field(0, ge=0, le=100)
    personaMatch: int = Field(0, ge=0, le=100)
    objectionHandling: int = Field(0, ge=0, le=100)
    visualHierarchy: int = Field(0, ge=0, le=100)


class Strength(BaseModel):
    id: str = Field(..., min_length=1)
    title: str = Field(..., min_length=1)
    detail: str = Field(..., min_length=1)


class Weakness(BaseModel):
    id: str = Field(..., min_length=1)
    title: str = Field(..., min_length=1)
    detail: str = Field(..., min_length=1)


class Opportunity(BaseModel):
    id: str = Field(..., min_length=1)
    title: str = Field(..., min_length=1)
    effort: Literal['Low', 'Medium', 'High']
    impact: str = Field(..., min_length=1)
    confidence: int = Field(..., ge=0, le=100)


class BeforeAfter(BaseModel):
    id: str = Field(..., min_length=1)
    label: str = Field(..., min_length=1)
    before: str = Field(..., min_length=1)
    after: str = Field(..., min_length=1)
    lift: str = Field(..., min_length=1)


class MatrixPoint(BaseModel):
    id: str = Field(..., min_length=1)
    label: str = Field(..., min_length=1)
    effort: int = Field(..., ge=0, le=100)
    impact: int = Field(..., ge=0, le=100)
    type: Literal['high', 'medium', 'low']


class SectionScore(BaseModel):
    name: str = Field(..., min_length=1)
    score: int = Field(..., ge=0, le=100)
    summary: str = Field(..., min_length=1)


class EvidenceItem(BaseModel):
    id: str = Field(..., min_length=1)
    priority: Literal['high', 'medium', 'low']
    title: str = Field(..., min_length=1)
    problem: str = Field(..., min_length=1)
    evidence: str = Field(..., min_length=1)
    impact: str = Field(..., min_length=1)
    recommendation: str = Field(..., min_length=1)
    confidence: int = Field(..., ge=0, le=100)
    confidenceNote: Optional[str] = None


class RecommendationItem(BaseModel):
    id: str = Field(..., min_length=1)
    problem: str = Field(..., min_length=1)
    why: str = Field(..., min_length=1)
    fix: str = Field(..., min_length=1)
    expectedLift: str = Field(..., min_length=1)
    confidence: int = Field(..., ge=0, le=100)


class ExperimentItem(BaseModel):
    id: str = Field(..., min_length=1)
    hypothesis: str = Field(..., min_length=1)
    variation: str = Field(..., min_length=1)
    metric: str = Field(..., min_length=1)
    expectedLift: str = Field(..., min_length=1)


# ── Create Schema (POST /api/analyses) ──────────────────────────────

class AnalysisCreate(BaseModel):
    """Request body for creating a new analysis."""
    adType: str = Field(..., min_length=1, max_length=20)
    adCopy: Optional[str] = Field(None, max_length=600)
    landingUrl: str = Field(..., min_length=1)
    competitorUrl: Optional[str] = None


# ── Create Response ─────────────────────────────────────────────────

class AnalysisCreateResponse(BaseModel):
    """Immediate response after creating an analysis (before processing)."""
    id: str
    status: str
    adType: str
    adCopy: Optional[str] = None
    landingUrl: str
    competitorUrl: Optional[str] = None
    screenshot: Optional[str] = None


# ── Full Read Schema (GET /api/analyses/:id) ────────────────────────

class AnalysisRead(BaseModel):
    """Complete analysis response — the master data shape for the frontend."""
    id: str
    createdAt: str
    adType: str
    adCopy: Optional[str] = None
    landingUrl: str

    overall: int = 0
    executiveSummary: str = ""

    scores: ScoreBreakdown = ScoreBreakdown()

    strengths: List[Strength] = []
    weaknesses: List[Weakness] = []
    opportunities: List[Opportunity] = []
    beforeAfter: List[BeforeAfter] = []
    matrix: List[MatrixPoint] = []
    evidence: List[EvidenceItem] = []
    sections: List[SectionScore] = []
    experiments: List[ExperimentItem] = []
    recommendations: List[RecommendationItem] = []

    # Internal status — frontend uses this for loading states
    status: Optional[str] = None


# ── List Item Schema (rows in GET /api/analyses) ────────────────────

class AnalysisListItem(BaseModel):
    """Lightweight row for the history list / recent analyses widget."""
    id: str
    title: str
    adType: str
    url: str
    status: str
    score: Optional[int] = None
    createdAt: str


# ── List Response ───────────────────────────────────────────────────

class AnalysisListResponse(BaseModel):
    """Paginated list of analyses for GET /api/analyses."""
    rows: List[AnalysisListItem]
    total: int
    page: int
    pageSize: int


# ── Internal schema for LLM results ────────────────────────────────

class LLMAnalysisResult(BaseModel):
    """Structured output from the LLM provider — used internally only."""
    overall: int = Field(..., ge=0, le=100)
    executiveSummary: str = Field(..., min_length=1)
    scores: ScoreBreakdown
    strengths: List[Strength]
    weaknesses: List[Weakness]
    opportunities: List[Opportunity] = Field(..., min_length=5, max_length=5)
    beforeAfter: List[BeforeAfter]
    matrix: List[MatrixPoint]
    sections: List[SectionScore]
    evidence: List[EvidenceItem]
    recommendations: List[RecommendationItem]
    experiments: List[ExperimentItem]
