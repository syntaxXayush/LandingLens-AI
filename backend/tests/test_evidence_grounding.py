"""
Evidence grounding tests — validate that the analysis prompt and LLM
contract correctly enforce source attribution and prohibit invented data.
"""
import pytest
from app.prompts.analysis_prompt import build_analysis_prompt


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
