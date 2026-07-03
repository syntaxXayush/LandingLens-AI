// =============================================================================
// LandingLens AI — Shared Domain Types (JSDoc)
// =============================================================================
// Single source of truth for object shapes used across services and UI.
// Backend integration: align response payloads with these typedefs and the
// frontend will consume them without any code changes.
//
// Authoring style: JSDoc instead of .ts to match the rest of the JS-only repo.
// VS Code / TS Server reads these natively for IntelliSense.
// =============================================================================

/* ---------- Enums / unions ---------- */

/** @typedef {'google'|'facebook'|'instagram'|'linkedin'|'tiktok'|'x'} AdPlatform */
/** @typedef {'high'|'medium'|'low'} Priority */
/** @typedef {'completed'|'processing'|'failed'|'draft'} AnalysisStatus */
/** @typedef {'Low'|'Medium'|'High'} EffortLevel */

/* ---------- Scoring ---------- */

/**
 * @typedef {Object} ScoreBreakdown
 * @property {number} matchScore
 * @property {number} trustScore
 * @property {number} offerScore
 * @property {number} messageConsistency
 * @property {number} ctaConsistency
 * @property {number} personaMatch
 * @property {number} objectionHandling
 * @property {number} visualHierarchy
 */

/* ---------- Analysis primitives ---------- */

/**
 * @typedef {Object} EvidenceItem
 * @property {string} id
 * @property {Priority} priority
 * @property {string} title
 * @property {string} problem
 * @property {string} evidence
 * @property {string} impact
 * @property {string} recommendation
 * @property {number} confidence            // 0–100
 * @property {string} [confidenceNote]      // short explanation of confidence basis
 */

/**
 * @typedef {Object} Strength
 * @property {string} id
 * @property {string} title
 * @property {string} detail
 */

/** @typedef {Strength} Weakness */

/**
 * @typedef {Object} Opportunity
 * @property {string} id
 * @property {string} title
 * @property {EffortLevel} effort
 * @property {string} impact                // human-formatted, e.g. "+18% signups"
 * @property {number} confidence
 */

/**
 * @typedef {Object} BeforeAfter
 * @property {string} id
 * @property {string} label
 * @property {string} before
 * @property {string} after
 * @property {string} lift
 */

/**
 * @typedef {Object} MatrixPoint
 * @property {string} id
 * @property {string} label
 * @property {number} effort                // 0–100
 * @property {number} impact                // 0–100
 * @property {Priority} type
 */

/**
 * @typedef {Object} SectionScore
 * @property {string} name
 * @property {number} score
 * @property {string} summary
 */

/**
 * @typedef {Object} Recommendation
 * @property {string} id
 * @property {string} problem
 * @property {string} why
 * @property {string} fix
 * @property {string} expectedLift
 * @property {number} confidence
 */

/**
 * @typedef {Object} Experiment
 * @property {string} id
 * @property {string} hypothesis
 * @property {string} variation
 * @property {string} metric
 * @property {string} expectedLift
 */

/* ---------- Top-level analysis envelope ---------- */

/**
 * @typedef {Object} Analysis
 * @property {string} id
 * @property {string} createdAt              // ISO-8601
 * @property {AdPlatform} adType
 * @property {string} adCopy
 * @property {string} landingUrl
 * @property {number} overall                // 0–100
 * @property {string} executiveSummary
 * @property {ScoreBreakdown} scores
 * @property {Strength[]} strengths
 * @property {Weakness[]} weaknesses
 * @property {Opportunity[]} opportunities
 * @property {BeforeAfter[]} beforeAfter
 * @property {MatrixPoint[]} matrix
 * @property {EvidenceItem[]} evidence
 * @property {SectionScore[]} sections
 * @property {Experiment[]} experiments
 * @property {Recommendation[]} recommendations
 */

/**
 * @typedef {Object} AnalysisCreatePayload
 * @property {AdPlatform} adType
 * @property {string} adCopy
 * @property {string} landingUrl
 * @property {string} [competitorUrl]
 * @property {string} [screenshot]
 */

/* ---------- History & insights ---------- */

/**
 * @typedef {Object} HistoryRow
 * @property {string} id
 * @property {string} title
 * @property {AdPlatform} adType
 * @property {string} url
 * @property {AnalysisStatus} status
 * @property {number|null} score
 * @property {string} createdAt
 */

/**
 * @typedef {Object} HistoryQuery
 * @property {string} [query]
 * @property {AnalysisStatus|'all'} [status]
 * @property {number} [page]
 * @property {number} [pageSize]
 */

/**
 * @typedef {Object} HistoryListResponse
 * @property {HistoryRow[]} rows
 * @property {number} total
 * @property {number} page
 * @property {number} pageSize
 */

/**
 * @typedef {Object} WorkspaceStats
 * @property {number} totalAnalyses
 * @property {number} avgScore
 * @property {number} highPriorityIssues
 * @property {number} expectedLift
 * @property {{ totalAnalyses: number, avgScore: number, highPriorityIssues: number, expectedLift: number }} weeklyDelta
 */

/**
 * @typedef {Object} TrendPoint
 * @property {string} day                   // formatted label e.g. "Jun 12"
 * @property {number} analyses
 * @property {number} score
 */

/**
 * @typedef {Object} PlatformShare
 * @property {string} name
 * @property {number} value
 * @property {string} fill                  // CSS color (HSL token)
 */

/**
 * @typedef {Object} ActivityItem
 * @property {string} id
 * @property {string} actor
 * @property {string} action
 * @property {string} target
 * @property {string} time                  // human-relative
 * @property {'check'|'beaker'|'sparkles'|'settings'|'download'} icon
 */

/* ---------- Settings ---------- */

/**
 * @typedef {Object} NotificationPrefs
 * @property {boolean} weeklyDigest
 * @property {boolean} productUpdates
 */

/**
 * @typedef {Object} Settings
 * @property {string} workspaceName
 * @property {string} apiKey
 * @property {NotificationPrefs} notifications
 */

/** @typedef {Partial<Settings>} SettingsPatch */

export {}  // ensure this file is treated as a module by tooling
