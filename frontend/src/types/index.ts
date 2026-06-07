export interface AIApp {
  id: number
  name: string
  description: string
  url: string
  category: string
  tags: string
  logo_url: string
  provider: string
  api_available: number
  api_docs_url: string
  is_active: number
  visit_count: number
  rating: number
  created_at: string | null
  updated_at: string | null
}

export interface ChatMessage {
  role: 'user' | 'assistant'
  content: string
}

export interface ChatRequest {
  message: string
  history: { role: string; content: string }[]
}

export interface ChatResponse {
  reply: string
  suggested_apps: AIApp[]
  intent: string
  direct_answer: boolean
}
