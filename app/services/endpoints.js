// Centralized API endpoint registry.
//
// Every service module imports paths from here. When the backend ships,
// only this file (and the `mockResolve` calls in services) needs to change.
// All paths are relative to the apiClient `baseURL` (= '/api').

const BASE_URL = process.env.NEXT_PUBLIC_API_URL || 'http://localhost:8000'
export const API_PREFIX = `${BASE_URL}/api/v1`
export const endpoints = {
  // Analyses ----------------------------------------------------------------
  analyses: {
    list: '/analyses',                            // GET    → paginated list
    create: '/analyses',                          // POST   → create new analysis
    detail: (id) => `/analyses/${id}`,            // GET    → single analysis
    remove: (id) => `/analyses/${id}`,            // DELETE → delete analysis
    experiments: (id) => `/analyses/${id}/experiments`, // POST → regenerate experiments
    export: (id) => `/analyses/${id}/export`,     // GET    → export PDF (future)
  },

  // Workspace stats & insights ----------------------------------------------
  stats: {
    summary: '/stats/summary',                    // GET → workspace KPIs
    trends: '/stats/trends',                      // GET → 14-day trends
    platformDistribution: '/stats/platforms',     // GET → platform mix
    activity: '/stats/activity',                  // GET → activity timeline
  },

  // Settings ----------------------------------------------------------------
  settings: {
    get: '/settings',                             // GET
    update: '/settings',                          // PATCH
  },
}

// HTTP methods enum — keeps service callsites consistent.
export const HTTP = Object.freeze({
  GET: 'GET', POST: 'POST', PATCH: 'PATCH', PUT: 'PUT', DELETE: 'DELETE',
})
