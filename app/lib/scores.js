/**
 * scores.js — Shared score axis definitions and mapping utilities.
 *
 * Single source of truth for the 8 ScoreBreakdown axes.
 * Both ConversionScorecard and RadarScoreChart must use this module
 * so labels and values cannot drift between the two components.
 *
 * Field names match the backend ScoreBreakdown Pydantic model exactly.
 */

/** @type {{ key: string, label: string, radarLabel: string }[]} */
export const SCORE_AXES = [
  { key: 'matchScore',         label: 'Match Score',          radarLabel: 'Match'      },
  { key: 'trustScore',         label: 'Trust Score',          radarLabel: 'Trust'      },
  { key: 'offerScore',         label: 'Offer Score',          radarLabel: 'Offer'      },
  { key: 'messageConsistency', label: 'Message Consistency',  radarLabel: 'Message'    },
  { key: 'ctaConsistency',     label: 'CTA Consistency',      radarLabel: 'CTA'        },
  { key: 'personaMatch',       label: 'Persona Match',        radarLabel: 'Persona'    },
  { key: 'objectionHandling',  label: 'Objection Handling',   radarLabel: 'Objection'  },
  { key: 'visualHierarchy',    label: 'Visual Hierarchy',     radarLabel: 'Visual'     },
]

/**
 * Map a ScoreBreakdown object to the array format required by Recharts RadarChart.
 *
 * Intentionally does NOT substitute fallback values for missing keys.
 * A missing key produces `value: undefined`, which will appear as a gap
 * in the chart and expose the data contract bug rather than silently hiding it.
 *
 * @param {Record<string, number>} scores — The `scores` object from the API response.
 * @returns {{ key: string, value: number | undefined }[]}
 */
export function scoreToRadarData(scores) {
  return SCORE_AXES.map(({ key, radarLabel }) => ({
    subject: radarLabel,
    score: scores[key],
  }))
}
