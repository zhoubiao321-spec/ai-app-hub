const API_BASE = import.meta.env.VITE_API_BASE || '/api'

async function handleResponse(res: Response) {
  if (!res.ok) {
    const text = await res.text().catch(() => '')
    throw new Error(text || `HTTP ${res.status}`)
  }
  return res.json()
}

export async function fetchApps(category?: string, search?: string) {
  const params = new URLSearchParams()
  if (category) params.set('category', category)
  if (search) params.set('search', search)
  const res = await fetch(`${API_BASE}/apps?${params}`)
  return handleResponse(res)
}

export async function fetchCategories() {
  const res = await fetch(`${API_BASE}/apps/categories`)
  return handleResponse(res)
}

export async function visitApp(appId: number) {
  const res = await fetch(`${API_BASE}/apps/${appId}/visit`, { method: 'POST' })
  return handleResponse(res)
}

export async function chat(message: string, history: { role: string; content: string }[]) {
  const res = await fetch(`${API_BASE}/chat`, {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify({ message, history }),
  })
  return handleResponse(res)
}

export async function seedApps() {
  const res = await fetch(`${API_BASE}/crawler/seed`, { method: 'POST' })
  return handleResponse(res)
}

export async function healthCheck() {
  const res = await fetch(`${API_BASE}/health`)
  return handleResponse(res)
}
