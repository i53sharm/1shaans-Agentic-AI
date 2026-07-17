import type {
  Building,
  ChatResponse,
  InventorySummary,
  Listing,
  MarketOverview,
  PortfolioData,
  ToolSchema,
} from '../types'

const API_BASE = '/api'

async function fetchJson<T>(url: string, options?: RequestInit): Promise<T> {
  const response = await fetch(`${API_BASE}${url}`, {
    headers: { 'Content-Type': 'application/json' },
    ...options,
  })
  if (!response.ok) {
    const error = await response.text()
    throw new Error(error || `Request failed: ${response.status}`)
  }
  return response.json()
}

export const api = {
  health: () =>
    fetchJson<{ status: string; model: string; data_source?: string }>('/health'),

  getListings: () => fetchJson<{ listings: Listing[]; source: string }>('/listings'),

  getMarket: (city = 'Toronto') =>
    fetchJson<MarketOverview>(`/market?city=${encodeURIComponent(city)}`),

  getInventory: () => fetchJson<InventorySummary>('/inventory'),

  getTools: () => fetchJson<{ tools: ToolSchema[] }>('/tools'),

  chat: (message: string, history: Array<{ role: string; content: string }>) =>
    fetchJson<ChatResponse>('/chat', {
      method: 'POST',
      body: JSON.stringify({ message, history }),
    }),

  // compat
  getBuildings: () => fetchJson<{ buildings: Building[] }>('/buildings'),
  getPortfolio: () => fetchJson<PortfolioData>('/portfolio'),
}
