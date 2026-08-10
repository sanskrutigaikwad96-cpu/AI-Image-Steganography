import axios from 'axios'

const API_BASE = import.meta.env.VITE_API_BASE || 'http://localhost:8000'

export function encodeImage(file, message, password) {
  const form = new FormData()
  form.append('file', file)
  form.append('message', message)
  form.append('password', password)
  return fetch(`${API_BASE}/api/encode`, { method: 'POST', body: form })
}

export function decodeImage(file, password) {
  const form = new FormData()
  form.append('file', file)
  form.append('password', password)
  return fetch(`${API_BASE}/api/decode`, { method: 'POST', body: form })
}

export function predictImage(file) {
  const form = new FormData()
  form.append('file', file)
  return fetch(`${API_BASE}/api/predict`, { method: 'POST', body: form })
}

export function modelStatus() {
  return fetch(`${API_BASE}/api/model/status`)
}

export function downloadModel(url) {
  const form = new FormData()
  form.append('url', url)
  return fetch(`${API_BASE}/api/model/download`, { method: 'POST', body: form })
}
