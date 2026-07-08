/**
 * Unit tests for lib/scores.js
 *
 * Tests:
 * 1. SCORE_AXES contains exactly 8 axes with correct keys
 * 2. scoreToRadarData maps all 8 real score fields from ScoreBreakdown
 * 3. Zero score produces value: 0
 * 4. 100 score produces value: 100
 * 5. Missing score field produces value: undefined (exposes contract bug, not silent 0)
 * 6. SCORE_AXES keys match the exact backend ScoreBreakdown field names
 */

import { SCORE_AXES, scoreToRadarData } from '../scores.js'

// The canonical 8 field names from the backend ScoreBreakdown schema
const EXPECTED_KEYS = [
  'matchScore',
  'trustScore',
  'offerScore',
  'messageConsistency',
  'ctaConsistency',
  'personaMatch',
  'objectionHandling',
  'visualHierarchy',
]

describe('SCORE_AXES', () => {
  test('contains exactly 8 axes', () => {
    expect(SCORE_AXES).toHaveLength(8)
  })

  test('keys match the backend ScoreBreakdown field names exactly', () => {
    const keys = SCORE_AXES.map((a) => a.key)
    expect(keys).toEqual(EXPECTED_KEYS)
  })

  test('every axis has a non-empty label and radarLabel', () => {
    SCORE_AXES.forEach(({ key, label, radarLabel }) => {
      expect(label.length).toBeGreaterThan(0)
      expect(radarLabel.length).toBeGreaterThan(0)
    })
  })
})

describe('scoreToRadarData', () => {
  const FULL_SCORES = {
    matchScore: 60,
    trustScore: 40,
    offerScore: 100,
    messageConsistency: 85,
    ctaConsistency: 10,
    personaMatch: 80,
    objectionHandling: 50,
    visualHierarchy: 65,
  }

  test('maps all 8 real score fields from a full ScoreBreakdown object', () => {
    const result = scoreToRadarData(FULL_SCORES)
    expect(result).toHaveLength(8)

    expect(result[0]).toEqual({ subject: 'Match', score: 60 })
    expect(result[1]).toEqual({ subject: 'Trust', score: 40 })
    expect(result[2]).toEqual({ subject: 'Offer', score: 100 })
    expect(result[3]).toEqual({ subject: 'Message', score: 85 })
    expect(result[4]).toEqual({ subject: 'CTA', score: 10 })
    expect(result[5]).toEqual({ subject: 'Persona', score: 80 })
    expect(result[6]).toEqual({ subject: 'Objection', score: 50 })
    expect(result[7]).toEqual({ subject: 'Visual', score: 65 })
  })

  test('zero score produces score: 0 (not undefined or null)', () => {
    const scores = { ...FULL_SCORES, matchScore: 0 }
    const result = scoreToRadarData(scores)
    expect(result[0].score).toBe(0)
  })

  test('100 score produces score: 100', () => {
    const scores = { ...FULL_SCORES, offerScore: 100 }
    const result = scoreToRadarData(scores)
    expect(result[2].score).toBe(100)
  })

  test('all-zero scores still produce 8 items each with score 0', () => {
    const allZero = {
      matchScore: 0,
      trustScore: 0,
      offerScore: 0,
      messageConsistency: 0,
      ctaConsistency: 0,
      personaMatch: 0,
      objectionHandling: 0,
      visualHierarchy: 0,
    }
    const result = scoreToRadarData(allZero)
    expect(result).toHaveLength(8)
    result.forEach((item) => expect(item.score).toBe(0))
  })

  test('all-100 scores produce 8 items each with score 100', () => {
    const allHundred = {
      matchScore: 100,
      trustScore: 100,
      offerScore: 100,
      messageConsistency: 100,
      ctaConsistency: 100,
      personaMatch: 100,
      objectionHandling: 100,
      visualHierarchy: 100,
    }
    const result = scoreToRadarData(allHundred)
    result.forEach((item) => expect(item.score).toBe(100))
  })

  test('missing score field produces score: undefined — exposes data contract bug rather than silently substituting 0', () => {
    // Simulate a malformed API response missing one field
    const incomplete = {
      matchScore: 60,
      trustScore: 40,
      // offerScore is intentionally missing
      messageConsistency: 85,
      ctaConsistency: 10,
      personaMatch: 80,
      objectionHandling: 50,
      visualHierarchy: 65,
    }
    const result = scoreToRadarData(incomplete)
    const offerEntry = result.find((r) => r.subject === 'Offer')
    // Must NOT silently substitute 0 — undefined exposes the contract bug
    expect(offerEntry.score).toBeUndefined()
  })

  test('output radar labels are the short radarLabel strings (not the full key names)', () => {
    const result = scoreToRadarData(FULL_SCORES)
    const keys = result.map((r) => r.subject)
    expect(keys).toEqual(['Match', 'Trust', 'Offer', 'Message', 'CTA', 'Persona', 'Objection', 'Visual'])
  })

  test('returns a new array each call (no mutation)', () => {
    const r1 = scoreToRadarData(FULL_SCORES)
    const r2 = scoreToRadarData(FULL_SCORES)
    expect(r1).not.toBe(r2)
  })
})
