import { apiClient } from './apiClient'
import { endpoints } from './endpoints'

export const analysisService = {
  /**
   * Submit a new analysis. Backend: POST /api/v1/analyses
   */
  create: async (payload) => {
    const formData = new FormData()
    formData.append('adType', payload.adType)
    formData.append('landingUrl', payload.landingUrl)
    
    if (payload.adCopy) {
      formData.append('adCopy', payload.adCopy)
    }
    if (payload.competitorUrl) {
      formData.append('competitorUrl', payload.competitorUrl)
    }
    if (payload.screenshot) {
      formData.append('screenshot', payload.screenshot)
    }
    
    // axios automatically sets multipart/form-data boundary when passing FormData
    return apiClient.post(endpoints.analyses.create, formData).then(r => r.data.data)
  },

  /**
   * Fetch one analysis. Backend: GET /api/v1/analyses/:id
   */
  getById: async (id) => {
    return apiClient.get(endpoints.analyses.detail(id)).then(r => r.data.data)
  },

  /**
   * Delete one analysis. Backend: DELETE /api/v1/analyses/:id
   */
  delete: async (id) => {
    return apiClient.delete(endpoints.analyses.remove(id))
  },

  /**
   * Regenerate experiments. Backend: POST /api/v1/analyses/:id/experiments
   */
  regenerateExperiments: async (id) => {
    return apiClient.post(endpoints.analyses.experiments(id)).then(r => r.data.data)
  },
}

export const analysisEndpoints = endpoints.analyses
