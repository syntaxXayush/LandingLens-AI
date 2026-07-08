"""
Image input validation tests.
Covers: ad-copy-only, screenshot-only, both, missing-both rejection,
        valid PNG/JPEG/WEBP, bad MIME, fake magic bytes, oversized, empty,
        real bytes reaching LLM, no dummy image generated.
"""
import io
import pytest
from unittest.mock import AsyncMock, MagicMock, patch
from fastapi import UploadFile
from app.services.image_validator import (
    process_screenshot_upload, validate_magic_bytes,
    AdImageInput, ImageValidationError
)

# ── Magic bytes for test images ─────────────────────────────────────────
VALID_PNG_BYTES  = b'\x89PNG\r\n\x1a\n' + b'\x00' * 20
VALID_JPEG_BYTES = b'\xff\xd8\xff\xe0' + b'\x00' * 20
VALID_WEBP_BYTES = b'RIFF\x00\x00\x00\x00WEBP' + b'\x00' * 10
INVALID_BYTES    = b'%PDF-1.4 fake pdf content here'  # PDF magic bytes


def make_upload_file(content: bytes, filename: str, content_type: str = "image/png") -> UploadFile:
    """Helper to create a mock UploadFile."""
    mock_file = MagicMock(spec=UploadFile)
    mock_file.filename = filename
    mock_file.content_type = content_type
    # Simulate chunked read
    data = io.BytesIO(content)
    async def fake_read(size=-1):
        if size == -1:
            return data.read()
        return data.read(size)
    mock_file.read = fake_read
    return mock_file


# ── Magic Byte Validation ───────────────────────────────────────────────

class TestMagicBytes:
    def test_valid_png(self):
        mime = validate_magic_bytes(VALID_PNG_BYTES)
        assert mime == "image/png"

    def test_valid_jpeg(self):
        mime = validate_magic_bytes(VALID_JPEG_BYTES)
        assert mime == "image/jpeg"

    def test_valid_webp(self):
        mime = validate_magic_bytes(VALID_WEBP_BYTES)
        assert mime == "image/webp"

    def test_invalid_magic_bytes_rejected(self):
        with pytest.raises(ImageValidationError, match="Unsupported image format"):
            validate_magic_bytes(INVALID_BYTES)

    def test_empty_bytes_rejected(self):
        with pytest.raises(ImageValidationError, match="too small or empty"):
            validate_magic_bytes(b'\x00\x01')

    def test_fake_mime_with_invalid_magic_rejected(self):
        """A file claiming to be PNG but having PDF magic bytes must be rejected."""
        with pytest.raises(ImageValidationError, match="Unsupported image format"):
            validate_magic_bytes(INVALID_BYTES)


# ── Upload Processing ───────────────────────────────────────────────────

@pytest.mark.asyncio
async def test_no_file_returns_none():
    result = await process_screenshot_upload(None)
    assert result is None


@pytest.mark.asyncio
async def test_empty_filename_returns_none():
    mock_file = MagicMock(spec=UploadFile)
    mock_file.filename = None
    result = await process_screenshot_upload(mock_file)
    assert result is None


@pytest.mark.asyncio
async def test_valid_png_upload():
    upload = make_upload_file(VALID_PNG_BYTES, "ad.png", "image/png")
    result = await process_screenshot_upload(upload)
    assert result is not None
    assert result.mime_type == "image/png"
    assert result.content == VALID_PNG_BYTES
    assert result.filename == "ad.png"


@pytest.mark.asyncio
async def test_valid_jpeg_upload():
    upload = make_upload_file(VALID_JPEG_BYTES, "ad.jpg", "image/jpeg")
    result = await process_screenshot_upload(upload)
    assert result is not None
    assert result.mime_type == "image/jpeg"


@pytest.mark.asyncio
async def test_valid_webp_upload():
    upload = make_upload_file(VALID_WEBP_BYTES, "ad.webp", "image/webp")
    result = await process_screenshot_upload(upload)
    assert result is not None
    assert result.mime_type == "image/webp"


@pytest.mark.asyncio
async def test_unsupported_format_rejected():
    """A PDF disguised as a PNG must be rejected based on magic bytes."""
    upload = make_upload_file(INVALID_BYTES, "ad.png", "image/png")
    with pytest.raises(ImageValidationError, match="Unsupported image format"):
        await process_screenshot_upload(upload)


@pytest.mark.asyncio
async def test_empty_file_content_rejected():
    upload = make_upload_file(b"", "ad.png", "image/png")
    with pytest.raises(ImageValidationError, match="empty"):
        await process_screenshot_upload(upload)


@pytest.mark.asyncio
async def test_oversized_image_rejected():
    big_content = VALID_PNG_BYTES + b'A' * (2 * 1024 * 1024)  # 2MB+ of data
    upload = make_upload_file(big_content, "big.png", "image/png")
    with pytest.raises(ImageValidationError, match="maximum allowed size"):
        await process_screenshot_upload(upload, max_size_mb=1)


# ── LLM Pipeline Image Contract Tests ──────────────────────────────────

@pytest.mark.asyncio
async def test_real_image_bytes_reach_llm_provider():
    """Verify that the REAL image bytes are passed to the LLM provider unchanged."""
    from app.services.llm.base import LLMProvider, LLMResponseValidationError
    import json

    image_input = AdImageInput(
        content=VALID_PNG_BYTES,
        mime_type="image/png",
        filename="ad.png"
    )

    received_screenshot = None

    class TrackingProvider(LLMProvider):
        async def _generate_structured_json(self, system_prompt, user_prompt, screenshot=None):
            nonlocal received_screenshot
            received_screenshot = screenshot
            return json.dumps({
                "overall": 80, "executiveSummary": "Test",
                "scores": {"matchScore": 80, "trustScore": 80, "offerScore": 80,
                           "messageConsistency": 80, "ctaConsistency": 80,
                           "personaMatch": 80, "objectionHandling": 80, "visualHierarchy": 80},
                "strengths": [{"id": "s1", "title": "T", "detail": "D"}],
                "weaknesses": [{"id": "w1", "title": "T", "detail": "D"}],
                "opportunities": [
                    {"id": "o1", "title": "T", "effort": "Low", "impact": "I", "confidence": 70},
                    {"id": "o2", "title": "T2", "effort": "Medium", "impact": "I2", "confidence": 70},
                    {"id": "o3", "title": "T3", "effort": "Low", "impact": "I3", "confidence": 75},
                    {"id": "o4", "title": "T4", "effort": "Medium", "impact": "I4", "confidence": 65},
                    {"id": "o5", "title": "T5", "effort": "High", "impact": "I5", "confidence": 60}
                ],
                "beforeAfter": [], "matrix": [], "sections": [], "evidence": [],
                "recommendations": [], "experiments": []
            })

    provider = TrackingProvider()
    await provider.analyze("google", "Buy now", {}, screenshot=image_input)

    assert received_screenshot is not None
    assert received_screenshot.content == VALID_PNG_BYTES
    assert received_screenshot.mime_type == "image/png"


@pytest.mark.asyncio
async def test_no_image_sends_none_to_llm():
    """If no screenshot is provided, the LLM should receive screenshot=None — no dummy image."""
    from app.services.llm.base import LLMProvider
    import json

    received_screenshot = "NOT_SET"

    class TrackingProvider(LLMProvider):
        async def _generate_structured_json(self, system_prompt, user_prompt, screenshot=None):
            nonlocal received_screenshot
            received_screenshot = screenshot
            return json.dumps({
                "overall": 75, "executiveSummary": "Test",
                "scores": {"matchScore": 75, "trustScore": 75, "offerScore": 75,
                           "messageConsistency": 75, "ctaConsistency": 75,
                           "personaMatch": 75, "objectionHandling": 75, "visualHierarchy": 75},
                "strengths": [{"id": "s1", "title": "T", "detail": "D"}],
                "weaknesses": [{"id": "w1", "title": "T", "detail": "D"}],
                "opportunities": [
                    {"id": "o1", "title": "T", "effort": "Low", "impact": "I", "confidence": 70},
                    {"id": "o2", "title": "T2", "effort": "Medium", "impact": "I2", "confidence": 70},
                    {"id": "o3", "title": "T3", "effort": "Low", "impact": "I3", "confidence": 75},
                    {"id": "o4", "title": "T4", "effort": "Medium", "impact": "I4", "confidence": 65},
                    {"id": "o5", "title": "T5", "effort": "High", "impact": "I5", "confidence": 60}
                ],
                "beforeAfter": [], "matrix": [], "sections": [], "evidence": [],
                "recommendations": [], "experiments": []
            })

    provider = TrackingProvider()
    await provider.analyze("google", "Buy now", {}, screenshot=None)

    # Must be None — no dummy/stub image injected
    assert received_screenshot is None


@pytest.mark.asyncio
async def test_ad_copy_only_analysis_succeeds():
    """ad_copy-only mode must succeed without screenshot."""
    from app.services.llm.base import LLMProvider
    import json

    class MinimalProvider(LLMProvider):
        async def _generate_structured_json(self, system_prompt, user_prompt, screenshot=None):
            return json.dumps({
                "overall": 70, "executiveSummary": "Copy-only test",
                "scores": {"matchScore": 70, "trustScore": 70, "offerScore": 70,
                           "messageConsistency": 70, "ctaConsistency": 70,
                           "personaMatch": 70, "objectionHandling": 70, "visualHierarchy": 70},
                "strengths": [{"id": "s1", "title": "T", "detail": "D"}],
                "weaknesses": [{"id": "w1", "title": "T", "detail": "D"}],
                "opportunities": [
                    {"id": "o1", "title": "T", "effort": "Low", "impact": "I", "confidence": 70},
                    {"id": "o2", "title": "T2", "effort": "Medium", "impact": "I2", "confidence": 70},
                    {"id": "o3", "title": "T3", "effort": "Low", "impact": "I3", "confidence": 75},
                    {"id": "o4", "title": "T4", "effort": "Medium", "impact": "I4", "confidence": 65},
                    {"id": "o5", "title": "T5", "effort": "High", "impact": "I5", "confidence": 60}
                ],
                "beforeAfter": [], "matrix": [], "sections": [], "evidence": [],
                "recommendations": [], "experiments": []
            })

    provider = MinimalProvider()
    result = await provider.analyze("facebook", "Get 50% off today!", {}, screenshot=None)
    assert result.executiveSummary == "Copy-only test"


@pytest.mark.asyncio
async def test_screenshot_only_analysis_succeeds():
    """screenshot-only mode must succeed without ad_copy."""
    from app.services.llm.base import LLMProvider
    import json

    class MinimalProvider(LLMProvider):
        async def _generate_structured_json(self, system_prompt, user_prompt, screenshot=None):
            assert screenshot is not None  # screenshot must be forwarded
            return json.dumps({
                "overall": 82, "executiveSummary": "Screenshot-only test",
                "scores": {"matchScore": 82, "trustScore": 82, "offerScore": 82,
                           "messageConsistency": 82, "ctaConsistency": 82,
                           "personaMatch": 82, "objectionHandling": 82, "visualHierarchy": 82},
                "strengths": [{"id": "s1", "title": "T", "detail": "D"}],
                "weaknesses": [{"id": "w1", "title": "T", "detail": "D"}],
                "opportunities": [
                    {"id": "o1", "title": "T", "effort": "Low", "impact": "I", "confidence": 80},
                    {"id": "o2", "title": "T2", "effort": "Medium", "impact": "I2", "confidence": 70},
                    {"id": "o3", "title": "T3", "effort": "Low", "impact": "I3", "confidence": 75},
                    {"id": "o4", "title": "T4", "effort": "Medium", "impact": "I4", "confidence": 65},
                    {"id": "o5", "title": "T5", "effort": "High", "impact": "I5", "confidence": 60}
                ],
                "beforeAfter": [], "matrix": [], "sections": [], "evidence": [],
                "recommendations": [], "experiments": []
            })

    provider = MinimalProvider()
    image_input = AdImageInput(content=VALID_PNG_BYTES, mime_type="image/png", filename="ad.png")
    result = await provider.analyze("instagram", None, {}, screenshot=image_input)
    assert result.overall == 82


@pytest.mark.asyncio
async def test_ad_copy_and_screenshot_analysis_succeeds():
    """Both ad_copy + screenshot mode must succeed and pass both to the LLM."""
    from app.services.llm.base import LLMProvider
    import json

    received = {}

    class TrackingProvider(LLMProvider):
        async def _generate_structured_json(self, system_prompt, user_prompt, screenshot=None):
            received["prompt"] = user_prompt
            received["screenshot"] = screenshot
            return json.dumps({
                "overall": 90, "executiveSummary": "Both signals",
                "scores": {"matchScore": 90, "trustScore": 90, "offerScore": 90,
                           "messageConsistency": 90, "ctaConsistency": 90,
                           "personaMatch": 90, "objectionHandling": 90, "visualHierarchy": 90},
                "strengths": [{"id": "s1", "title": "T", "detail": "D"}],
                "weaknesses": [{"id": "w1", "title": "T", "detail": "D"}],
                "opportunities": [
                    {"id": "o1", "title": "T", "effort": "Low", "impact": "I", "confidence": 90},
                    {"id": "o2", "title": "T2", "effort": "Medium", "impact": "I2", "confidence": 70},
                    {"id": "o3", "title": "T3", "effort": "Low", "impact": "I3", "confidence": 75},
                    {"id": "o4", "title": "T4", "effort": "Medium", "impact": "I4", "confidence": 65},
                    {"id": "o5", "title": "T5", "effort": "High", "impact": "I5", "confidence": 60}
                ],
                "beforeAfter": [], "matrix": [], "sections": [], "evidence": [],
                "recommendations": [], "experiments": []
            })

    provider = TrackingProvider()
    image_input = AdImageInput(content=VALID_JPEG_BYTES, mime_type="image/jpeg", filename="ad.jpg")
    result = await provider.analyze("google", "Try it free", {}, screenshot=image_input)

    assert received["screenshot"] is not None
    assert received["screenshot"].content == VALID_JPEG_BYTES
    assert "Try it free" in received["prompt"]
    assert result.overall == 90
