import { apiClient } from './apiClient'
import { endpoints } from './endpoints'

export const historyService = {
  /**
   * List analyses with pagination and filtering.
   */
  list: async ({ query = '', status = 'all', page = 1, pageSize = 8 } = {}) => {
    const params = new URLSearchParams()
    if (query) params.append('query', query)
    if (status && status !== 'all') params.append('status', status)
    params.append('page', page)
    params.append('pageSize', pageSize)
    
    return apiClient.get(`${endpoints.analyses.list}?${params.toString()}`).then(r => r.data.data)
  },

  /** 
   * Workspace KPI Summary 
   */
  stats: async () => {
    return apiClient.get(endpoints.stats.summary).then(r => r.data.data)
  },

  /** 
   * 14-day trend line
   */
  trends: async () => {
    return apiClient.get(endpoints.stats.trends).then(r => r.data.data)
  },

  /** 
   * Platform mix distribution
   */
  platformDistribution: async () => {
    return apiClient.get(endpoints.stats.platformDistribution).then(r => r.data.data)
  },

  /** 
   * Recent activity timeline
   */
  activity: async () => {
    return apiClient.get(endpoints.stats.activity).then(r => r.data.data)
  },
}

export const historyEndpoints = { analyses: endpoints.analyses, stats: endpoints.stats }
