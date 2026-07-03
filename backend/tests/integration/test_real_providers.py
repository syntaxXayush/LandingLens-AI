"""
Optional real-provider integration tests.

These tests call REAL paid APIs and are SKIPPED by default.

To run them:
    RUN_INTEGRATION_TESTS=true OPENAI_API_KEY=sk-... pytest tests/integration/ -m integration -v

Environment variables:
    RUN_INTEGRATION_TESTS   — must be 'true' to enable
    OPENAI_API_KEY          — required for OpenAI tests
    OPENAI_MODEL            — optional, defaults to gpt-4o
    GEMINI_API_KEY          — required for Gemini tests
    GEMINI_MODEL            — optional, defaults to gemini-2.5-pro
"""
import os
import pytest
from app.services.image_validator import AdImageInput

# ── Guard ────────────────────────────────────────────────────────────────
RUN_INTEGRATION = os.getenv("RUN_INTEGRATION_TESTS", "").lower() == "true"
skip_unless_integration = pytest.mark.skipif(
    not RUN_INTEGRATION,
    reason="Integration tests require RUN_INTEGRATION_TESTS=true"
)

# ── Minimal valid prompt data ────────────────────────────────────────────
MINIMAL_AD_COPY = "Try Acme CRM free for 14 days. Close more deals. No credit card needed."
MINIMAL_SCRAPED = {
    "url": "https://acme-crm.example.com",
    "title": "Acme CRM — Free Trial",
    "h1": ["Close More Deals, Faster"],
    "h2": ["Trusted by 10,000+ sales teams"],
    "cta_texts": ["Start Free Trial", "Watch Demo"],
    "body_paragraphs": [
        "Acme CRM helps your team automate follow-ups, track deals, and close more sales.",
        "Get started in minutes with no credit card required.",
        "Join thousands of high-performing sales teams worldwide."
    ],
    "trust_signals": ["SOC2 Certified", "GDPR Compliant"],
    "pricing_text": "Plans from $29/month. Annual billing saves 20%.",
    "testimonials": []
}


# ── OpenAI Integration Tests ─────────────────────────────────────────────

@pytest.mark.integration
@skip_unless_integration
@pytest.mark.asyncio
async def test_openai_real_api_text_only():
    """Real OpenAI call with ad copy only (no screenshot). Validates structured output."""
    from app.services.llm.openai_provider import OpenAIProvider
    from app.schemas.analysis import LLMAnalysisResult

    provider = OpenAIProvider()
    result = await provider.analyze(
        ad_type="google",
        ad_copy=MINIMAL_AD_COPY,
        scraped_data=MINIMAL_SCRAPED,
        screenshot=None
    )

    assert isinstance(result, LLMAnalysisResult)
    assert 0 <= result.overall <= 100
    assert len(result.executiveSummary) > 20
    assert len(result.evidence) >= 2
    assert len(result.recommendations) >= 2
    assert all(e.priority in ("high", "medium", "low") for e in result.evidence)


@pytest.mark.integration
@skip_unless_integration
@pytest.mark.asyncio
async def test_openai_real_api_with_screenshot():
    """Real OpenAI call with a real PNG screenshot attached."""
    from app.services.llm.openai_provider import OpenAIProvider
    from app.schemas.analysis import LLMAnalysisResult

    # Use a minimal valid PNG (1×1 red pixel, but real PNG magic bytes)
    valid_png = (
        b'\x89PNG\r\n\x1a\n\x00\x00\x00\rIHDR\x00\x00\x00\x01'
        b'\x00\x00\x00\x01\x08\x02\x00\x00\x00\x90wS\xde\x00\x00\x00'
        b'\x0cIDATx\x9cc\xf8\x0f\x00\x00\x01\x01\x00\x05\x18\xd8N'
        b'\x00\x00\x00\x00IEND\xaeB`\x82'
    )

    image = AdImageInput(content=valid_png, mime_type="image/png", filename="test_ad.png")

    provider = OpenAIProvider()
    result = await provider.analyze(
        ad_type="google",
        ad_copy=MINIMAL_AD_COPY,
        scraped_data=MINIMAL_SCRAPED,
        screenshot=image
    )

    assert isinstance(result, LLMAnalysisResult)
    assert 0 <= result.overall <= 100
    assert len(result.evidence) >= 2


# ── Gemini Integration Tests ─────────────────────────────────────────────

@pytest.mark.integration
@skip_unless_integration
@pytest.mark.asyncio
async def test_gemini_real_api_text_only():
    """Real Gemini call with ad copy only (no screenshot). Validates structured output."""
    from app.services.llm.gemini_provider import GeminiProvider
    from app.schemas.analysis import LLMAnalysisResult

    provider = GeminiProvider()
    result = await provider.analyze(
        ad_type="google",
        ad_copy=MINIMAL_AD_COPY,
        scraped_data=MINIMAL_SCRAPED,
        screenshot=None
    )

    assert isinstance(result, LLMAnalysisResult)
    assert 0 <= result.overall <= 100
    assert len(result.executiveSummary) > 20
    assert len(result.evidence) >= 2
    assert len(result.recommendations) >= 2


@pytest.mark.integration
@skip_unless_integration
@pytest.mark.asyncio
async def test_gemini_real_api_with_screenshot():
    """Real Gemini call with a real PNG screenshot attached."""
    from app.services.llm.gemini_provider import GeminiProvider
    from app.schemas.analysis import LLMAnalysisResult

    valid_png = (
        b'\x89PNG\r\n\x1a\n\x00\x00\x00\rIHDR\x00\x00\x00\x01'
        b'\x00\x00\x00\x01\x08\x02\x00\x00\x00\x90wS\xde\x00\x00\x00'
        b'\x0cIDATx\x9cc\xf8\x0f\x00\x00\x01\x01\x00\x05\x18\xd8N'
        b'\x00\x00\x00\x00IEND\xaeB`\x82'
    )

    image = AdImageInput(content=valid_png, mime_type="image/png", filename="test_ad.png")

    provider = GeminiProvider()
    result = await provider.analyze(
        ad_type="google",
        ad_copy=MINIMAL_AD_COPY,
        scraped_data=MINIMAL_SCRAPED,
        screenshot=image
    )

    assert isinstance(result, LLMAnalysisResult)
    assert 0 <= result.overall <= 100
    assert len(result.evidence) >= 2
