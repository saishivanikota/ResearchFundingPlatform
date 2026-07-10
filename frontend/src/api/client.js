import axios from 'axios'

// Relative by default so requests go through Vite's dev-server proxy
// (see vite.config.js) — same-origin, no CORS involved, and immune to
// Vite picking a different port when 5173 is already taken.
const API_BASE_URL = import.meta.env.VITE_API_BASE_URL || ''

const api = axios.create({
  baseURL: `${API_BASE_URL}/api/v1`,
})

api.interceptors.request.use((config) => {
  const token = localStorage.getItem('access_token')
  if (token) {
    config.headers.Authorization = `Bearer ${token}`
  }
  return config
})

export default api
