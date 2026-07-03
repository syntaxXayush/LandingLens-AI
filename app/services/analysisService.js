// Analysis service — the only place UI code learns about ad-LP audits.
//
// Real-backend wiring (after backend ships):
//   import { apiClient } from './apiClient'
//   import { endpoints } from './endpoints'
//   create: (payload) => apiClient.post(endpoints.analyses.create, payload).then(r => r.data),
//   getById: (id)   => apiClient.get(endpoints.analyses.detail(id)).then(r => r.data),
//   regenerateExperiments: (id) => apiClient.post(endpoints.analyses.experiments(id)).then(r => r.data),
//
// Until then we return shaped mocks. Mock data is centralized in `lib/mockData.js`
// and is intentionally absent from UI components.

import { mockResolve } from './apiClient'
import { endpoints } from './endpoints'
import { MOCK_ANALYSIS } from '@/lib/mockData'

/** @typedef {import('@/types').Analysis} Analysis */
/** @typedef {import('@/types').AnalysisCreatePayload} AnalysisCreatePayload */
/** @typedef {import('@/types').Experiment} Experiment */

export const analysisService = {
  /**
   * Submit a new analysis. Backend: POST /api/analyses
   * @param {AnalysisCreatePayload} payload
   * @returns {Promise<{ id: string, status: string } & AnalysisCreatePayload>}
   */
  create: async (payload) =>
    mockResolve({ id: MOCK_ANALYSIS.id, ...payload, status: 'processing' }, 800),

  /**
   * Fetch one analysis. Backend: GET /api/analyses/:id
   * @param {string} id
   * @returns {Promise<Analysis>}
   */
  getById: async (id) => mockResolve({ ...MOCK_ANALYSIS, id }, 700),

  /**
   * Regenerate experiments. Backend: POST /api/analyses/:id/experiments
   * @param {string} id
   * @returns {Promise<Experiment[]>}
   */
  regenerateExperiments: async (id) =>
    mockResolve(MOCK_ANALYSIS.experiments, 900),
}

// Endpoint paths kept in scope so callers can introspect during integration.
export const analysisEndpoints = endpoints.analyses
