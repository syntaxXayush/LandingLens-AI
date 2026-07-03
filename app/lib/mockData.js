// Mock fixtures for UI demo. Swap with real API responses.

export const MOCK_ANALYSIS = {
  id: 'an_8f3a92',
  createdAt: new Date().toISOString(),
  adType: 'google',
  adCopy: 'Cut your CAC in half. Get the AI tool 1,200+ growth teams use to ship landing pages that convert.',
  landingUrl: 'https://acme.com/pricing',
  overall: 72,
  executiveSummary: 'Your landing page underdelivers on two clear ad promises: a 50% discount and a frictionless free-trial flow. Trust signals are present but buried below the fold, and CTA hierarchy dilutes intent. Fixing the top 3 issues alone is expected to lift signups by 18–24% and cut bounce by 9–14% on cold paid traffic.',
  scores: {
    matchScore: 74, trustScore: 68, offerScore: 82, messageConsistency: 64,
    ctaConsistency: 58, personaMatch: 79, objectionHandling: 61, visualHierarchy: 77,
  },
  strengths: [
    { id: 's1', title: 'Strong offer positioning', detail: 'Pricing card is benefit-led and easy to scan within 3 seconds.' },
    { id: 's2', title: 'Brand voice consistency', detail: 'Tone matches ad creative — confident, modern, plain-English.' },
    { id: 's3', title: 'Persona-aligned hero copy', detail: 'Hero clearly speaks to growth marketers, matching ad targeting.' },
  ],
  weaknesses: [
    { id: 'w1', title: 'Promo promise breakage', detail: 'Ad headline promises 50% off; LP hero is silent on the discount.' },
    { id: 'w2', title: 'CTA verb divergence', detail: 'Ad says “Start Free Trial”; LP primary button says “Request demo”.' },
    { id: 'w3', title: 'No ATF social proof', detail: 'First testimonial appears at 62% scroll depth — too late for cold traffic.' },
  ],
  opportunities: [
    { id: 'o1', title: 'Surface the 50% promo in hero', effort: 'Low', impact: '+18% signups', confidence: 92 },
    { id: 'o2', title: 'Align primary CTA to “Start Free Trial”', effort: 'Low', impact: '+12% CTR', confidence: 96 },
    { id: 'o3', title: 'Add logo bar + rating above the fold', effort: 'Low', impact: '-11% bounce', confidence: 87 },
    { id: 'o4', title: 'Rewrite hero in outcome language', effort: 'Medium', impact: '+9% persona match', confidence: 78 },
    { id: 'o5', title: 'Add comparison table & FAQ block', effort: 'Medium', impact: '+7% engaged sessions', confidence: 71 },
  ],
  beforeAfter: [
    { id: 'ba1', label: 'Primary CTA', before: 'Request a demo', after: 'Start free trial', lift: '+12% CTR' },
    { id: 'ba2', label: 'Hero headline', before: 'The modern growth platform', after: 'Save 50% on your first year — ship LPs that convert', lift: '+18% signups' },
    { id: 'ba3', label: 'Above-the-fold proof', before: '(none)', after: 'Logos of 5 brands · 4.9/5 from 1,200 teams', lift: '-11% bounce' },
  ],
  matrix: [
    { id: 'm1', label: 'Mirror promo in hero', effort: 20, impact: 88, type: 'high' },
    { id: 'm2', label: 'Align CTA verb', effort: 12, impact: 82, type: 'high' },
    { id: 'm3', label: 'Add logo bar', effort: 25, impact: 70, type: 'medium' },
    { id: 'm4', label: 'Outcome-led hero', effort: 55, impact: 72, type: 'medium' },
    { id: 'm5', label: 'Comparison table', effort: 62, impact: 55, type: 'medium' },
    { id: 'm6', label: 'Visual hierarchy fix', effort: 30, impact: 42, type: 'low' },
    { id: 'm7', label: 'FAQ section', effort: 50, impact: 38, type: 'low' },
  ],
  evidence: [
    { id: 'e1', priority: 'high', title: 'Ad headline promises a discount the LP never mentions',
      problem: 'The ad promises "50% off for 7 days" but the landing page hero only shows the regular price.',
      evidence: 'Ad copy: "Get 50% off — this week only." LP hero: "Plans starting at $49/mo."',
      impact: 'High bounce risk for promo-driven clicks; expected CTR-to-signup drop of ~28%.',
      confidence: 92, confidenceNote: 'Based on 4 signal matches: headline parse, hero scan, pricing block, microcopy.',
      recommendation: 'Surface the 50% promo in the hero with a visible badge and matching countdown.' },
    { id: 'e2', priority: 'high', title: 'CTA verb mismatch between ad and landing page',
      problem: 'Ad CTA says "Start Free Trial" but landing page CTA says "Request Demo".',
      evidence: 'Ad: "Start your free trial →". LP primary button: "Request a demo".',
      impact: 'Visitors expecting frictionless signup hit a sales-gated flow.',
      confidence: 96, confidenceNote: 'Direct CTA-text comparison — unambiguous signal.',
      recommendation: 'Align CTAs: keep "Start Free Trial" as primary and "Request demo" as secondary.' },
    { id: 'e3', priority: 'medium', title: 'Missing social proof above the fold',
      problem: 'No customer logos, ratings, or quantifiable metric visible in the first viewport.',
      evidence: 'Hero contains only headline + button. First testimonial appears at scroll-depth 62%.',
      impact: 'Trust score drops for cold ad traffic, especially LinkedIn personas.',
      confidence: 87, confidenceNote: 'Viewport scan + scroll-depth analysis on the rendered DOM.',
      recommendation: 'Add a logo bar (5 well-known brands) and a "4.9/5 from 1,200 teams" microproof under CTA.' },
    { id: 'e4', priority: 'medium', title: 'Persona language drift',
      problem: 'Ad targets growth marketers but LP copy uses developer-centric jargon.',
      evidence: 'LP mentions "webhooks, SDK, schema" 4 times in first section.',
      impact: 'Reduces persona match for non-technical buyers from paid traffic.',
      confidence: 78, confidenceNote: 'Lexical persona model vs. ad targeting intent.',
      recommendation: 'Rewrite hero in outcome language: "Ship pages that convert, no dev required."' },
    { id: 'e5', priority: 'low', title: 'Visual hierarchy: secondary CTA competes with primary',
      problem: 'Secondary outline button has identical size and weight as primary.',
      evidence: 'Both buttons 48px height, same border radius, equal whitespace.',
      impact: 'Dilutes click intent on primary action.',
      confidence: 71, confidenceNote: 'DOM measurement of computed style on rendered page.',
      recommendation: 'Reduce secondary CTA to ghost variant and shift primary 8px right.' },
  ],
  sections: [
    { name: 'Hero Analysis', score: 74, summary: 'Headline echoes ad intent but lacks the promo hook and concrete proof point.' },
    { name: 'Offer Analysis', score: 82, summary: 'Pricing is clear; discount mechanic is missing despite ad emphasis.' },
    { name: 'Trust Signals', score: 61, summary: 'Logos buried; no security/compliance markers near CTA.' },
    { name: 'Social Proof', score: 58, summary: 'Single testimonial; no aggregate rating or volume metric.' },
    { name: 'Headline Match', score: 65, summary: 'Tone matches; specific numbers from ad are absent on LP.' },
    { name: 'CTA Match', score: 52, summary: 'Primary CTA verb diverges from ad. Major friction.' },
    { name: 'Product Positioning', score: 80, summary: 'Category positioning consistent across both surfaces.' },
    { name: 'Tone of Voice', score: 78, summary: 'Confident, modern, slight drift toward technical on LP.' },
    { name: 'Audience Match', score: 70, summary: 'LP skews technical while ad targets marketing leaders.' },
    { name: 'Missing Sections', score: 55, summary: 'No FAQ, no comparison table, no risk-reversal block.' },
  ],
  experiments: [
    { id: 'x1', hypothesis: 'Promo-aligned hero will lift signups from paid traffic.', variation: 'Add a 50% off badge + countdown in hero; replace headline to mirror ad copy.', metric: 'Signup conversion rate', expectedLift: '+18–24%' },
    { id: 'x2', hypothesis: 'Matching CTA verbs will reduce friction for trial-seekers.', variation: 'Primary CTA "Start Free Trial" + secondary ghost "Talk to sales".', metric: 'CTA click-through rate', expectedLift: '+12–16%' },
    { id: 'x3', hypothesis: 'Logo bar above fold increases trust for cold traffic.', variation: 'Add 5 logos + "4.9/5 from 1,200 teams" under hero CTA.', metric: 'Bounce rate (first 8s)', expectedLift: '-9–14%' },
  ],
  recommendations: [
    { id: 'r1', problem: 'Ad-LP promo mismatch', why: 'Promise breakage = bounce', fix: 'Mirror discount in hero with badge + countdown', expectedLift: '+18% signups', confidence: 92 },
    { id: 'r2', problem: 'CTA verb diverges', why: 'Sets wrong expectation', fix: 'Use "Start Free Trial" as primary on LP', expectedLift: '+12% CTR', confidence: 96 },
    { id: 'r3', problem: 'No social proof ATF', why: 'Cold traffic lacks trust anchor', fix: 'Logo bar + rating microproof under CTA', expectedLift: '-11% bounce', confidence: 87 },
  ],
}

export const MOCK_HISTORY = Array.from({ length: 22 }).map((_, i) => ({
  id: `an_${(1000 + i).toString(36)}`,
  title: ['Acme — Pricing LP', 'Northwind — Demo CTA', 'Globex — Trial Page', 'Initech — Webinar LP', 'Hooli — Free Tier'][i % 5],
  adType: ['google', 'facebook', 'linkedin', 'tiktok', 'x', 'instagram'][i % 6],
  url: ['acme.com/pricing', 'northwind.io/demo', 'globex.com/trial', 'initech.co/webinar', 'hooli.com/free'][i % 5],
  status: ['completed', 'completed', 'processing', 'completed', 'failed'][i % 5],
  score: [72, 81, null, 64, null][i % 5],
  createdAt: new Date(Date.now() - i * 86400000 * 0.7).toISOString(),
}))

export const MOCK_STATS = {
  totalAnalyses: 142, avgScore: 71, highPriorityIssues: 38, expectedLift: 22,
  weeklyDelta: { totalAnalyses: 12, avgScore: 4, highPriorityIssues: -6, expectedLift: 3 },
}

export const MOCK_TRENDS = Array.from({ length: 14 }).map((_, i) => ({
  day: new Date(Date.now() - (13 - i) * 86400000).toLocaleDateString('en-US', { month: 'short', day: 'numeric' }),
  analyses: [3, 5, 4, 7, 6, 9, 8, 6, 10, 12, 9, 11, 14, 12][i],
  score: [64, 66, 68, 65, 70, 71, 72, 69, 73, 74, 72, 75, 76, 74][i],
}))

export const MOCK_PLATFORM_DIST = [
  { name: 'Google', value: 48, fill: 'hsl(var(--chart-1))' },
  { name: 'Meta', value: 32, fill: 'hsl(var(--chart-2))' },
  { name: 'LinkedIn', value: 24, fill: 'hsl(var(--chart-3))' },
  { name: 'TikTok', value: 18, fill: 'hsl(var(--chart-4))' },
  { name: 'X', value: 12, fill: 'hsl(var(--chart-5))' },
]

export const MOCK_ACTIVITY = [
  { id: 'a1', actor: 'Sasha K.', action: 'completed an analysis', target: 'Acme — Pricing LP', time: '12m ago', icon: 'check' },
  { id: 'a2', actor: 'Marcus L.', action: 'shipped experiment', target: 'CTA verb alignment', time: '2h ago', icon: 'beaker' },
  { id: 'a3', actor: 'Priya R.', action: 'started analysis', target: 'Northwind — Demo CTA', time: '4h ago', icon: 'sparkles' },
  { id: 'a4', actor: 'You', action: 'updated workspace settings', target: 'Notifications', time: 'yesterday', icon: 'settings' },
  { id: 'a5', actor: 'Sasha K.', action: 'exported report', target: 'Globex — Trial Page', time: 'yesterday', icon: 'download' },
]
