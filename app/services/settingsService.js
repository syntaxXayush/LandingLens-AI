import { apiClient } from './apiClient'
import { endpoints } from './endpoints'

export const settingsService = {
  /**
   * Fetch current workspace settings. Backend: GET /api/v1/settings
   */
  get: async () => {
    return apiClient.get(endpoints.settings.get).then(r => r.data.data)
  },

  /**
   * Update workspace settings. Backend: PATCH /api/v1/settings
   */
  update: async (payload) => {
    return apiClient.patch(endpoints.settings.update, payload).then(r => r.data.data)
  },
}

export const settingsEndpoints = endpoints.settings
