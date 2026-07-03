// Workspace settings service.
//
// Real-backend wiring:
//   get:    apiClient.get(endpoints.settings.get).then(r => r.data)
//   update: apiClient.patch(endpoints.settings.update, patch).then(r => r.data)

import { mockResolve } from './apiClient'
import { endpoints } from './endpoints'

/** @typedef {import('@/types').Settings} Settings */
/** @typedef {import('@/types').SettingsPatch} SettingsPatch */

export const settingsService = {
  /** @returns {Promise<Settings>} */
  get: async () => mockResolve({
    workspaceName: 'Acme Growth',
    apiKey: '',
    notifications: { weeklyDigest: true, productUpdates: false },
  }, 300),

  /**
   * @param {SettingsPatch} patch
   * @returns {Promise<{ ok: true, patch: SettingsPatch }>}
   */
  update: async (patch) => mockResolve({ ok: true, patch }, 400),
}

export const settingsEndpoints = endpoints.settings
