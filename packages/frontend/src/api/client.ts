import axios from 'axios'

const apiClient = axios.create({ baseURL: '/api/v1', timeout: 30000 })

apiClient.interceptors.response.use(
  (res) => res,
  (err) => { console.error('API Error:', err.response?.status); return Promise.reject(err) }
)

export default apiClient
