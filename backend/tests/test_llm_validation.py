"""
Comprehensive LLM provider tests.
Covers: valid response, malformed JSON, schema-invalid response, successful repair,
        failed repair, score out-of-range, invalid priority, invalid effort,
        missing required evidence fields, provider timeout, transient retry,
        rate-limit retry, permanent failure no infinite retry.
"""
import json
import pytest
from unittest.mock import AsyncMock, patch
from pydantic import ValidationError
from app.services.llm.base import LLMProvider, LLMResponseValidationError


# ── Helpers ─────────────────────────────────────────────────────────────

def make_valid_json(**overrides) -> str:
    base = {
        "overall": 80,
        "executiveSummary": "Solid alignment between ad and page.",
        "scores": {
            "matchScore": 80, "trustScore": 75, "offerScore": 82,
            "messageConsistency": 78, "ctaConsistency": 85,
            "personaMatch": 72, "objectionHandling": 68, "visualHierarchy": 88
        },
        "strengths": [
            {"id": "s1", "title": "Strong CTA", "detail": "CTA is prominent."},
            {"id": "s2", "title": "Clear headline", "detail": "H1 matches ad intent."}
        ],
        "weaknesses": [
            {"id": "w1", "title": "Missing social proof", "detail": "No reviews visible."},
            {"id": "w2", "title": "Pricing buried", "detail": "Pricing requires scrolling."}
        ],
        "opportunities": [
            {"id": "o1", "title": "Add trust badges", "effort": "Low", "impact": "Increase CVR by ~10%", "confidence": 80},
            {"id": "o2", "title": "A/B headline", "effort": "Medium", "impact": "Lift CTR by ~5%", "confidence": 70}
        ],
        "beforeAfter": [
            {"id": "ba1", "label": "Hero Headline", "before": "Welcome", "after": "Close More Deals Today", "lift": "+12% CVR"}
        ],
        "matrix": [
            {"id": "m1", "label": "Trust badges", "effort": 20, "impact": 70, "type": "high"}
        ],
        "sections": [
            {"name": "Hero", "score": 82, "summary": "Strong visual with clear value prop."}
        ],
        "evidence": [
            {
                "id": "ev1", "priority": "high",
                "title": "Message Mismatch",
                "problem": "Ad promises 50% off but page shows no discount.",
                "evidence": "Ad copy: '50% off today' [source: ad]. Landing page pricing section shows no discount. [source: landing_page]",
                "impact": "User confusion leads to higher bounce.",
                "recommendation": "Add a banner matching the discount offer on the landing page.",
                "confidence": 90,
                "confidenceNote": None
            },
            {
                "id": "ev2", "priority": "medium",
                "title": "CTA Mismatch",
                "problem": "Ad says 'Sign Up Free' but landing page CTA says 'Get Started'.",
                "evidence": "Ad copy: 'Sign Up Free' [source: ad]. CTA on page: 'Get Started' [source: landing_page]",
                "impact": "Reduces message continuity.",
                "recommendation": "Align CTA text across ad and page.",
                "confidence": 85,
                "confidenceNote": None
            }
        ],
        "recommendations": [
            {"id": "r1", "problem": "Missing discount on page", "why": "Users expect what was advertised.", "fix": "Add discount banner", "expectedLift": "+8% CVR", "confidence": 85},
            {"id": "r2", "problem": "CTA text mismatch", "why": "Breaks message continuity.", "fix": "Update CTA to 'Sign Up Free'", "expectedLift": "+4% CVR", "confidence": 75}
        ],
        "experiments": [
            {"id": "ex1", "hypothesis": "Adding discount banner increases CVR.", "variation": "Banner with 50% off", "metric": "CVR", "expectedLift": "+8%"},
            {"id": "ex2", "hypothesis": "CTA alignment improves CTR.", "variation": "Unified CTA text", "metric": "CTR", "expectedLift": "+5%"}
        ]
    }
    base.update(overrides)
    return json.dumps(base)


class ControllableProvider(LLMProvider):
    """A test provider that returns pre-configured responses in sequence."""
    def __init__(self, responses: list[str]):
        self._responses = iter(responses)

    async def _generate_structured_json(self, system_prompt, user_prompt, screenshot=None):
        return next(self._responses)


# ── Valid Response ──────────────────────────────────────────────────────

@pytest.mark.asyncio
async def test_valid_structured_response_succeeds():
    provider = ControllableProvider([make_valid_json()])
    result = await provider.analyze("google", "Buy now", {})
    assert result.overall == 80
    assert result.executiveSummary == "Solid alignment between ad and page."
    assert len(result.evidence) == 2
    assert len(result.recommendations) == 2


# ── Malformed JSON ──────────────────────────────────────────────────────

@pytest.mark.asyncio
async def test_malformed_json_triggers_repair():
    """First call returns broken JSON; second call (repair) returns valid JSON."""
    malformed = "{ this is not valid json at all }"
    repaired = make_valid_json()

    provider = ControllableProvider([malformed, repaired])
    result = await provider.analyze("google", "Buy now", {})
    assert result.overall == 80


@pytest.mark.asyncio
async def test_malformed_json_repair_also_fails_raises_error():
    """Both initial and repair calls return malformed JSON → must raise."""
    malformed = "not json"
    provider = ControllableProvider([malformed, malformed])

    with pytest.raises(LLMResponseValidationError):
        await provider.analyze("google", "Buy now", {})


# ── Schema Validation ───────────────────────────────────────────────────

@pytest.mark.asyncio
async def test_score_above_100_triggers_repair_and_succeeds():
    invalid = make_valid_json(overall=150)    # overall > 100
    valid = make_valid_json(overall=80)

    provider = ControllableProvider([invalid, valid])
    result = await provider.analyze("google", "Buy now", {})
    assert result.overall == 80


@pytest.mark.asyncio
async def test_score_above_100_repair_fails_raises_error():
    invalid = make_valid_json(overall=999)
    provider = ControllableProvider([invalid, invalid])

    with pytest.raises(LLMResponseValidationError):
        await provider.analyze("google", "Buy now", {})


@pytest.mark.asyncio
async def test_invalid_priority_triggers_repair():
    """evidence[0].priority must be 'high'|'medium'|'low'."""
    evidence_with_bad_priority = [
        {
            "id": "ev1", "priority": "critical",   # invalid literal
            "title": "T", "problem": "P", "evidence": "E [source: ad]",
            "impact": "I", "recommendation": "R", "confidence": 80
        },
        {
            "id": "ev2", "priority": "medium",
            "title": "T2", "problem": "P2", "evidence": "E2 [source: landing_page]",
            "impact": "I2", "recommendation": "R2", "confidence": 70
        }
    ]
    invalid = make_valid_json(evidence=evidence_with_bad_priority)
    valid = make_valid_json()

    provider = ControllableProvider([invalid, valid])
    result = await provider.analyze("google", "Buy now", {})
    assert result.overall == 80


@pytest.mark.asyncio
async def test_invalid_effort_triggers_repair():
    """opportunities[0].effort must be 'Low'|'Medium'|'High'."""
    bad_opps = [
        {"id": "o1", "title": "T", "effort": "very-easy", "impact": "I", "confidence": 70}  # invalid
    ]
    invalid = make_valid_json(opportunities=bad_opps)
    valid = make_valid_json()

    provider = ControllableProvider([invalid, valid])
    result = await provider.analyze("google", "Buy now", {})
    assert result.overall == 80


@pytest.mark.asyncio
async def test_missing_required_evidence_fields_triggers_repair():
    """Evidence item missing 'recommendation' must trigger repair."""
    bad_evidence = [
        {
            "id": "ev1", "priority": "high",
            "title": "T", "problem": "P", "evidence": "E",
            "impact": "I"
            # Missing: recommendation, confidence
        }
    ]
    invalid = make_valid_json(evidence=bad_evidence)
    valid = make_valid_json()

    provider = ControllableProvider([invalid, valid])
    result = await provider.analyze("google", "Buy now", {})
    assert len(result.evidence) == 2


# ── Retry Behaviour ─────────────────────────────────────────────────────

@pytest.mark.asyncio
async def test_transient_network_error_retried_then_succeeds():
    """
    OpenAIProvider retries APIConnectionError. We test with a mock that
    raises on first call and succeeds on second.
    """
    import openai
    from app.services.llm.openai_provider import OpenAIProvider

    provider = OpenAIProvider()
    call_count = 0

    async def fake_create(**kwargs):
        nonlocal call_count
        call_count += 1
        if call_count == 1:
            raise openai.APIConnectionError(request=MagicMock())
        # Return valid JSON on second call
        mock_msg = MagicMock()
        mock_msg.content = make_valid_json()
        mock_choice = MagicMock()
        mock_choice.message = mock_msg
        mock_resp = MagicMock()
        mock_resp.choices = [mock_choice]
        return mock_resp

    with patch.object(provider.client.chat.completions, "create", side_effect=fake_create):
        result = await provider._generate_structured_json("sys", "usr")

    assert call_count == 2


@pytest.mark.asyncio
async def test_rate_limit_error_retried():
    """RateLimitError should be retried."""
    import openai
    from app.services.llm.openai_provider import OpenAIProvider
    from unittest.mock import MagicMock

    provider = OpenAIProvider()
    call_count = 0

    async def fake_create(**kwargs):
        nonlocal call_count
        call_count += 1
        if call_count < 3:
            raise openai.RateLimitError(message="rate limit", response=MagicMock(), body={})
        mock_msg = MagicMock()
        mock_msg.content = make_valid_json()
        mock_choice = MagicMock()
        mock_choice.message = mock_msg
        mock_resp = MagicMock()
        mock_resp.choices = [mock_choice]
        return mock_resp

    with patch.object(provider.client.chat.completions, "create", side_effect=fake_create):
        result = await provider._generate_structured_json("sys", "usr")

    assert call_count == 3


@pytest.mark.asyncio
async def test_permanent_failure_does_not_retry_more_than_3():
    """Tenacity must stop at 3 attempts for retryable errors."""
    import openai
    from app.services.llm.openai_provider import OpenAIProvider
    from app.services.llm.base import LLMProviderError
    from unittest.mock import MagicMock

    provider = OpenAIProvider()
    call_count = 0

    async def fake_create(**kwargs):
        nonlocal call_count
        call_count += 1
        raise openai.APIConnectionError(request=MagicMock())

    with patch.object(provider.client.chat.completions, "create", side_effect=fake_create):
        with pytest.raises(Exception):  # Tenacity re-raises after max attempts
            await provider._generate_structured_json("sys", "usr")

    assert call_count == 3


# Need MagicMock available at module level
from unittest.mock import MagicMock
