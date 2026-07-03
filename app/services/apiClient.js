// Single shared HTTP client. Backend swap = remove `mockResolve` from services
// and use `apiClient.get/post/...` calls against these endpoints.

import axios from 'axios'
import { API_PREFIX } from './endpoints'

export const apiClient = axios.create({
  baseURL: API_PREFIX,
  timeout: 30000,
  headers: { 'Content-Type': 'application/json' },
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
    const message = err?.response?.data?.error || err?.message || 'Request failed'
    return Promise.reject(new Error(message))
  }
)

// Mock helpers — remove from services when backend is connected.
export const mockResolve = (data, delay = 600) =>
  new Promise((resolve) => setTimeout(() => resolve(data), delay))

export const mockReject = (message, delay = 400) =>
  new Promise((_, reject) => setTimeout(() => reject(new Error(message)), delay))
