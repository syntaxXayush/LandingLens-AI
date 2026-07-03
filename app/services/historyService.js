// History & workspace insights service.
//
// Real-backend wiring:
//   list:                 apiClient.get(endpoints.analyses.list, { params }).then(r => r.data)
//   stats:                apiClient.get(endpoints.stats.summary).then(r => r.data)
//   trends:               apiClient.get(endpoints.stats.trends).then(r => r.data)
//   platformDistribution: apiClient.get(endpoints.stats.platformDistribution).then(r => r.data)
//   activity:             apiClient.get(endpoints.stats.activity).then(r => r.data)

import { mockResolve } from './apiClient'
import { endpoints } from './endpoints'
import {
  MOCK_HISTORY, MOCK_STATS, MOCK_TRENDS,
  MOCK_PLATFORM_DIST, MOCK_ACTIVITY
} from '@/lib/mockData'

/** @typedef {import('@/types').HistoryQuery} HistoryQuery */
/** @typedef {import('@/types').HistoryListResponse} HistoryListResponse */
/** @typedef {import('@/types').WorkspaceStats} WorkspaceStats */
/** @typedef {import('@/types').TrendPoint} TrendPoint */
/** @typedef {import('@/types').PlatformShare} PlatformShare */
/** @typedef {import('@/types').ActivityItem} ActivityItem */

export const historyService = {
  /**
   * @param {HistoryQuery} [params]
   * @returns {Promise<HistoryListResponse>}
   */
  list: async ({ query = '', status = 'all', page = 1, pageSize = 8 } = {}) => {
    let rows = [...MOCK_HISTORY]
    if (query) rows = rows.filter(r => (r.title + r.url).toLowerCase().includes(query.toLowerCase()))
    if (status !== 'all') rows = rows.filter(r => r.status === status)
    const total = rows.length
    const start = (page - 1) * pageSize
    return mockResolve({ rows: rows.slice(start, start + pageSize), total, page, pageSize }, 500)
  },

  /** @returns {Promise<WorkspaceStats>} */
  stats: async () => mockResolve(MOCK_STATS, 400),

  /** @returns {Promise<TrendPoint[]>} */
  trends: async () => mockResolve(MOCK_TRENDS, 400),

  /** @returns {Promise<PlatformShare[]>} */
  platformDistribution: async () => mockResolve(MOCK_PLATFORM_DIST, 400),

  /** @returns {Promise<ActivityItem[]>} */
  activity: async () => mockResolve(MOCK_ACTIVITY, 350),
}

export const historyEndpoints = { analyses: endpoints.analyses, stats: endpoints.stats }
