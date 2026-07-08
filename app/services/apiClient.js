// Single shared HTTP client. Backend swap = remove `mockResolve` from services
// and use `apiClient.get/post/...` calls against these endpoints.

import axios from 'axios'
import { API_PREFIX } from './endpoints'

export const apiClient = axios.create({
  baseURL: API_PREFIX,
  timeout: 120000, // 2 min — allows scraper + LLM processing time
  // NOTE: Do NOT set a default Content-Type here.
  // FormData requests need the browser to auto-set multipart/form-data with
  // the correct boundary. A hardcoded application/json would break file uploads.
})

// Attach auth token here once auth lands.
apiClient.interceptors.request.use((config) => {
  // const token = typeof window !== 'undefined' ? localStorage.getItem('auth_token') : null
  // if (token) config.headers.Authorization = `Bearer ${token}`
  return config
})

// Normalize errors so the UI layer always receives `Error` with a clean message.
apiClient.interceptors.response.use(
  (res) => res,
  (err) => {
    // 1. Network / Server Down
    if (!err.response) {
      return Promise.reject(new Error('Backend is unavailable. Please check your connection or start the server.'))
    }

    // 2. Parse error response
    const status = err.response.status
    const data = err.response.data || {}
    let message = data.error || data.detail || err.message || 'Request failed'

    // Handle known cases based on user requirements:
    if (status === 400 && message.includes('Invalid URL')) {
      message = 'Invalid URL: Please provide a valid HTTP/HTTPS URL.'
    } else if (status === 403 && message.includes('SSRF')) {
      message = 'Security Policy Violation: Local or private IPs are not allowed.'
    } else if (status === 404) {
      message = 'Analysis not found or already deleted.'
    } else if (status === 422) {
      if (Array.isArray(data.detail)) {
        // Handle FastAPI Pydantic validation errors elegantly
        message = data.detail.map(d => `${d.loc.slice(-1)}: ${d.msg}`).join(', ')
      }
      if (message.includes('adCopy')) {
        message = 'Missing ad evidence: You must provide at least one of ad copy or a screenshot.'
      }
    } else if (status === 504 || message.includes('timeout')) {
      message = 'Request timed out. The scraper or LLM took too long.'
    } else if (status === 413 || message.toLowerCase().includes('size')) {
      message = 'File too large. Maximum supported image size is 10MB.'
    } else if (status === 415 || message.toLowerCase().includes('image format') || message.toLowerCase().includes('magic bytes')) {
      message = 'Unsupported image format. Please use PNG, JPEG, or WEBP.'
    }

    return Promise.reject(new Error(message))
  }
)
