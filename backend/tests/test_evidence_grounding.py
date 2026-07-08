"""
Evidence grounding tests — validate that the analysis prompt and LLM
contract correctly enforce source attribution and prohibit invented data.
"""
import pytest
from app.prompts.analysis_prompt import build_analysis_prompt
from app.prompts.system_prompt import SYSTEM_PROMPT


class TestEvidenceGrounding:

    def test_prompt_includes_source_annotation_rules(self):
        prompt = build_analysis_prompt("google", "Buy now", {}, has_screenshot=False)
        assert "[source: ad]" in prompt
        assert "[source: landing_page]" in prompt
        assert "[source: both]" in prompt

    def test_prompt_prohibits_invented_pricing(self):
        prompt = build_analysis_prompt("google", "Buy now", {}, has_screenshot=False)
        assert "pricing" in prompt.lower()
        assert "NEVER" in prompt or "Do NOT" in prompt

    def test_prompt_prohibits_invented_testimonials(self):
        prompt = build_analysis_prompt("google", "Buy now", {}, has_screenshot=False)
        assert "testimonials" in prompt.lower()

    def test_prompt_prohibits_invented_guarantees(self):
        prompt = build_analysis_prompt("google", "Buy now", {}, has_screenshot=False)
        assert "guarantee" in prompt.lower()

    def test_prompt_prohibits_invented_discounts(self):
        prompt = build_analysis_prompt("google", "Buy now", {}, has_screenshot=False)
        assert "discount" in prompt.lower()

    def test_prompt_prohibits_invented_proof(self):
        prompt = build_analysis_prompt("google", "Buy now", {}, has_screenshot=False)
        assert "proof" in prompt.lower() or "social proof" in prompt.lower()

    def test_missing_signals_represented_explicitly_mentioned(self):
        prompt = build_analysis_prompt("google", "Buy now", {}, has_screenshot=False)
        assert "absent" in prompt.lower() or "absence" in prompt.lower() or "ABSENT" in prompt

    def test_ad_copy_only_prompt_has_no_screenshot_instruction(self):
        prompt = build_analysis_prompt("google", "Buy now", {}, has_screenshot=False)
        assert "extract from the attached screenshot" not in prompt

    def test_screenshot_only_prompt_instructs_extraction(self):
        prompt = build_analysis_prompt("google", None, {}, has_screenshot=True)
        assert "extract" in prompt.lower()
        assert "screenshot" in prompt.lower()
        # Must tell the model to derive value prop, CTA, offer etc. from image
        assert "value proposition" in prompt.lower() or "CTA" in prompt or "offer" in prompt.lower()

    def test_both_ad_copy_and_screenshot_prompt_mentions_both(self):
        prompt = build_analysis_prompt("google", "Buy now 50% off", {}, has_screenshot=True)
        assert "Buy now 50% off" in prompt
        assert "screenshot" in prompt.lower()
        assert "complementary" in prompt.lower() or "both" in prompt.lower()

    def test_landing_page_fields_included_in_prompt(self):
        scraped = {
            "url": "https://example.com",
            "title": "Acme CRM",
            "h1": ["Close More Deals"],
            "cta_texts": ["Start Free Trial"],
            "body_paragraphs": ["Paragraph one.", "Paragraph two."],
            "trust_signals": ["ISO certified"],
            "pricing_text": "$49/month"
        }
        prompt = build_analysis_prompt("google", "Try now", scraped, has_screenshot=False)
        assert "Acme CRM" in prompt
        assert "Close More Deals" in prompt
        assert "Start Free Trial" in prompt
        assert "ISO certified" in prompt
        assert "$49/month" in prompt

    def test_empty_scraped_data_does_not_crash(self):
        """An empty scrape result should not cause KeyError or TypeError."""
        prompt = build_analysis_prompt("facebook", "Ad copy here", {}, has_screenshot=False)
        assert len(prompt) > 100  # Some content was generated


class TestUnverifiedCommercialClaims:
    """Verify that the prompts enforce the unverified commercial claims rule."""

    def test_analysis_prompt_contains_unverified_claims_rule(self):
        """The analysis prompt must contain the unverified commercial claims rule."""
        prompt = build_analysis_prompt("google", "Save 40% today!", {}, has_screenshot=False)
        lower = prompt.lower()
        assert "unverified commercial claim" in lower

    def test_analysis_prompt_prohibits_direct_discount_recommendation(self):
        """The prompt must instruct the model NOT to directly recommend adding
        an unsupported discount claim to the landing page."""
        prompt = build_analysis_prompt("google", "Save 40% on MacBook", {}, has_screenshot=False)
        lower = prompt.lower()
        assert "never recommend converting an unverified ad claim" in lower or \
               "never recommend converting" in lower

    def test_analysis_prompt_requires_verification_first_logic(self):
        """The prompt must require verification-first reasoning:
        verify → if verified, align → if not verified, remove from ad."""
        prompt = build_analysis_prompt("google", "Free AirPods included", {}, has_screenshot=False)
        lower = prompt.lower()
        assert "verif" in lower  # verify / verification / verified
        assert "advertiser" in lower or "business" in lower
        # Must mention both branches: align page if verified, remove from ad if not
        assert "aligning the landing page" in lower or "align" in lower
        assert "removing" in lower or "correcting" in lower or "remove" in lower

    def test_analysis_prompt_before_after_rule_present(self):
        """The prompt must contain the before/after rule prohibiting
        unverified claims from being stated as factual in the 'after' field."""
        prompt = build_analysis_prompt("google", "50% off everything", {}, has_screenshot=False)
        lower = prompt.lower()
        assert "before/after" in lower or "beforeafter" in lower
        assert "never present an unsupported commercial claim as factual" in lower or \
               "must never present an unsupported commercial claim as factual" in lower

    def test_system_prompt_contains_unverified_claims_rule(self):
        """The system prompt must also contain the unverified claims rule
        so it applies regardless of the user prompt composition."""
        lower = SYSTEM_PROMPT.lower()
        assert "unverified commercial claim" in lower

    def test_system_prompt_prohibits_direct_discount_recommendation(self):
        """The system prompt must prohibit directly recommending unverified claims."""
        lower = SYSTEM_PROMPT.lower()
        assert "must not reuse, restate, transform, or embed" in lower or \
               "must not directly recommend" in lower

    def test_system_prompt_covers_all_claim_categories(self):
        """The system prompt must list all required claim categories."""
        lower = SYSTEM_PROMPT.lower()
        assert "discount" in lower
        assert "free product" in lower or "free" in lower
        assert "guarantee" in lower
        assert "limited-time" in lower or "urgency" in lower
        assert "performance" in lower
        assert "financial" in lower
        assert "availability" in lower
        assert "shipping" in lower

    def test_system_prompt_before_after_wrong_correct_examples(self):
        """The system prompt must contain concrete WRONG/CORRECT examples
        for before/after entries involving unverified claims."""
        assert "WRONG" in SYSTEM_PROMPT or "INCORRECT" in SYSTEM_PROMPT
        assert "CORRECT" in SYSTEM_PROMPT
        assert "offer verification" in SYSTEM_PROMPT.lower() or \
               "after offer verification" in SYSTEM_PROMPT.lower()

    def test_global_invariant_covers_all_fields(self):
        """The prompt must explicitly mandate consistency across all output fields."""
        lower = SYSTEM_PROMPT.lower()
        assert "global cross-field invariant" in lower
        assert "executivesummary" in lower
        assert "recommendations" in lower
        assert "opportunities" in lower
        assert "experiments" in lower

    def test_system_prompt_requires_conditional_cta_recommendations(self):
        """The prompt must contain examples of conditional language for CTAs."""
        lower = SYSTEM_PROMPT.lower()
        assert "allowed cta recommendation" in lower
        assert "if the 40% discount is verified" in lower
        
    def test_system_prompt_prohibits_unverified_claims_in_experiments(self):
        """The prompt must prohibit using unverified claims directly in experiments."""
        lower = SYSTEM_PROMPT.lower()
        assert "not allowed (experiment variant)" in lower
        assert "claim your free airpods" in lower
        
    def test_analysis_prompt_enforces_cross_field_consistency(self):
        """The analysis prompt must explicitly mention cross-field consistency."""
        prompt = build_analysis_prompt("google", "Free gifts", {}, has_screenshot=False)
        lower = prompt.lower()
        assert "cross-field consistency" in lower
        assert "contradict itself" in lower

