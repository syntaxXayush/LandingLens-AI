from typing import Optional

def build_analysis_prompt(
    ad_type: str,
    ad_copy: Optional[str],
    scraped_data: dict,
    has_screenshot: bool
) -> str:
    """
    Builds the main user prompt for the analysis.

    Supports three modes:
      1. ad_copy only       — text-only path
      2. screenshot only    — model extracts ad signals from the image
      3. ad_copy + screenshot — both serve as ad evidence
    """
    # ── Ad Evidence Section ─────────────────────────────────────────
    if ad_copy and has_screenshot:
        ad_section = f"""=== AD CAMPAIGN ===
Ad Platform: {ad_type}
Ad Copy (text):
{ad_copy}

[An ad screenshot is also attached. Treat both the text copy and the screenshot image as complementary ad evidence.
Use the screenshot to capture visual framing, offer design, CTA button style, imagery, urgency signals, and social proof not present in the text copy.]
"""
    elif has_screenshot and not ad_copy:
        ad_section = f"""=== AD CAMPAIGN ===
Ad Platform: {ad_type}
Ad Copy: [Not provided — extract from the attached screenshot]

[An ad screenshot has been provided WITHOUT text copy. You MUST extract the following directly from the image:
- The primary value proposition / headline
- The offer (discount, free trial, pricing, etc.)
- Target audience persona signals (language, demographics, pain points)
- CTA text and visual style
- Any proof elements (reviews, badges, awards, logos)
- Product or service framing

Do NOT skip or default any of these signals. Derive them from the screenshot.]
"""
    else:
        # ad_copy only, no screenshot
        ad_section = f"""=== AD CAMPAIGN ===
Ad Platform: {ad_type}
Ad Copy:
{ad_copy}
"""

    # ── Landing Page Section ────────────────────────────────────────
    body_paragraphs = scraped_data.get("body_paragraphs", [])
    body_text = " | ".join(body_paragraphs[:30]) if body_paragraphs else "(none extracted)"

    landing_section = f"""=== LANDING PAGE EXTRACTION ===
URL: {scraped_data.get('url', '(unknown)')}
Title: {scraped_data.get('title', '(none)')}
Meta Description: {scraped_data.get('meta_description', '(none)')}
H1: {scraped_data.get('h1', [])}
H2: {scraped_data.get('h2', [])}
H3: {scraped_data.get('h3', [])}
CTAs: {scraped_data.get('cta_texts', [])}
Pricing/Offer hints: {scraped_data.get('pricing_text', '(none)')}
Trust Signals: {scraped_data.get('trust_signals', [])}
Testimonials: {scraped_data.get('testimonials', [])}
Body Context:
{body_text}
"""

    # ── Grounding Rules ─────────────────────────────────────────────
    grounding_rules = """=== EVIDENCE GROUNDING RULES ===
CRITICAL: You are an evidence-grounded analyst. Strictly follow these rules:

1. Every finding must cite which input source supports it:
   - Use [source: ad] for claims derived from ad copy or the ad screenshot.
   - Use [source: landing_page] for claims derived from the landing page scrape.
   - Use [source: both] when both sources support the finding.

2. If a signal is ABSENT from the inputs, you MUST represent that absence explicitly.
   - e.g. "No pricing information visible in the landing page scrape."
   - Do NOT assume or infer pricing, testimonials, guarantees, discounts, or proof that are not present in the extracted data.

3. NEVER invent:
   - Specific pricing figures not found in the page extraction
   - Testimonials or reviews not found in the page extraction
   - Guarantee language not found in the page extraction
   - Discount percentages or offers not mentioned in the ad or page
   - Social proof numbers not present in the data

4. If you lack information to rate a score axis confidently, score it conservatively (40-60) and include a confidenceNote explaining why.

5. UNVERIFIED COMMERCIAL CLAIMS — GLOBAL INVARIANT:
   If a commercial claim (discount, free product, etc.) is NOT supported by the landing-page evidence, you MUST treat it as unverified across ALL fields.
   You must NEVER recommend converting an unverified ad claim into landing-page copy, CTA copy, experiment variants, or future-state statements without an explicit "verify first" condition.
   
   State that the ad claim is not verified, and recommend verifying the offer or claim with the advertiser/business. If verified, recommend aligning the landing page. If not, recommend correcting the ad.

6. CROSS-FIELD CONSISTENCY:
   Your reasoning must not contradict itself. If you state an offer is unverified in your findings or recommendations, you MUST NOT recommend adding that exact offer to a CTA or in the 'after' field of a beforeAfter entry.
   - INCORRECT: Recommending "Use 'Get Your 40% Student Discount Now'" when the 40% discount is unverified.
   - CORRECT: "After offer verification, align the CTA to reflect the confirmed promotion."
   The "after" field in beforeAfter entries must NEVER present an unsupported commercial claim as factual.
"""

    # ── Output Schema ───────────────────────────────────────────────
    schema_section = """=== OUTPUT FORMAT ===
Produce a single raw JSON object (no markdown wrapping). Match this schema EXACTLY:

{
  "overall": <int 0-100>,
  "executiveSummary": "<string>",
  "scores": {
    "matchScore": <int 0-100>,
    "trustScore": <int 0-100>,
    "offerScore": <int 0-100>,
    "messageConsistency": <int 0-100>,
    "ctaConsistency": <int 0-100>,
    "personaMatch": <int 0-100>,
    "objectionHandling": <int 0-100>,
    "visualHierarchy": <int 0-100>
  },
  "strengths": [{"id": "<unique_str>", "title": "<string>", "detail": "<string>"}],
  "weaknesses": [{"id": "<unique_str>", "title": "<string>", "detail": "<string>"}],
  "opportunities": [
    EXACTLY 5 items, ranked by expected impact and confidence (highest first).
    Each must be grounded in actual ad/landing-page evidence — no generic CRO advice.
    Format: {"id": "<unique_str>", "title": "<string>", "effort": "Low|Medium|High", "impact": "<string>", "confidence": <int 0-100>}
  ],
  "beforeAfter": [{"id": "<unique_str>", "label": "<string>", "before": "<string>", "after": "<string>", "lift": "<string>"}],
  "matrix": [{"id": "<unique_str>", "label": "<string>", "effort": <int 0-100>, "impact": <int 0-100>, "type": "high|medium|low"}],
  "sections": [{"name": "<string>", "score": <int 0-100>, "summary": "<string>"}],
  "evidence": [
    {
      "id": "<unique_str>",
      "priority": "high|medium|low",
      "title": "<string>",
      "problem": "<string>",
      "evidence": "<string> [source: ad|landing_page|both]",
      "impact": "<string>",
      "recommendation": "<string>",
      "confidence": <int 0-100>,
      "confidenceNote": "<optional string>"
    }
  ],
  "recommendations": [{"id": "<unique_str>", "problem": "<string>", "why": "<string>", "fix": "<string>", "expectedLift": "<string>", "confidence": <int 0-100>}],
  "experiments": [{"id": "<unique_str>", "hypothesis": "<string>", "variation": "<string>", "metric": "<string>", "expectedLift": "<string>"}]
}

Requirements:
- opportunities MUST contain EXACTLY 5 items — no more, no fewer. This is a hard contract.
- Each opportunity must be grounded in actual evidence from the ad or landing page. Generic CRO advice is rejected.
- Opportunities must be ranked: highest expected impact and confidence first.
- All other lists (evidence, recommendations) must contain at least 2 items.
- All scores must be integers between 0 and 100.
- All id fields must be unique strings.
- Do not omit any key.
"""

    return f"{ad_section}\n{landing_section}\n{grounding_rules}\n{schema_section}"
