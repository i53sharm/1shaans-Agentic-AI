export interface Listing {
  id: string
  status: string
  listing_type: string
  address: string
  city: string
  state: string
  zip: string
  neighborhood: string
  price: number
  beds: number
  baths: number
  sqft: number
  lot_sqft: number
  year_built: number
  property_type: string
  days_on_market: number
  list_date: string
  hoa: number
  garage: number
  description: string
  features: string[]
  agent: string
  brokerage: string
  price_per_sqft: number
  estimated_value: number
  rent_estimate: number
}

export interface MarketOverview {
  success: boolean
  market: {
    city: string
    state: string
    median_list_price: number
    median_sale_price: number
    avg_days_on_market: number
    active_listings: number
    months_of_inventory: number
    price_change_yoy: number
    avg_price_per_sqft: number
    market_temperature: string
    notes: string
  }
  snapshot: {
    active_in_inventory: number
    stale_listings_30d_plus: number
    fresh_listings_10d_or_less: number
    stale_ids: string[]
    fresh_ids: string[]
  }
}

export interface InventorySummary {
  success: boolean
  summary: {
    active_sales: number
    pending: number
    active_rentals: number
    total_active_list_volume: number
    avg_days_on_market: number
    listings_by_agent: Record<string, number>
    data_source: string
  }
  active_listings: Listing[]
  pending_listings: Listing[]
}

/** @deprecated kept for transitional components */
export interface Building {
  name: string
  location: string
  address: string
  total_sqft: number
  floors: number
  occupancy_rate: number
  occupied_desks: number
  total_desks: number
  available_desks: number
  quarterly_cost: number
  cost_per_sqft: number
  amenities: string[]
  listing_id?: string
  days_on_market?: number
  beds?: number
  baths?: number
  property_type?: string
  status?: string
}

export interface PortfolioData {
  success: boolean
  portfolio_summary: {
    total_buildings: number
    total_capacity: number
    total_occupied: number
    total_available: number
    overall_occupancy_rate: number
    total_quarterly_costs: number
    cost_per_desk: number
  }
  building_summaries: Array<{
    building: string
    location: string
    occupancy_rate: number
    quarterly_cost: number
    available: number
  }>
  recommendations: Array<{
    recommendation: string
    reason: string
    action: string
  }>
  inventory?: InventorySummary
  market?: MarketOverview['market']
}

export interface ToolExecution {
  tool: string
  params: Record<string, unknown>
  data?: Record<string, unknown>
  error?: string
  success: boolean
  duration_ms: number
}

export interface ChatMessage {
  role: 'user' | 'assistant'
  content: string
  toolExecutions?: ToolExecution[]
  plan?: Record<string, unknown>
  metadata?: Record<string, unknown>
}

export interface ChatResponse {
  response: string
  plan: Record<string, unknown>
  tool_executions: ToolExecution[]
  analysis: Record<string, unknown>
  metadata: Record<string, unknown>
}

export interface ToolSchema {
  name: string
  description: string
  parameters: Record<string, unknown>
}
