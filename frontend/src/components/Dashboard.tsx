import {
  DollarSign,
  Home,
  Clock,
  Thermometer,
  AlertTriangle,
  Lightbulb,
  TrendingUp,
} from 'lucide-react'
import type { InventorySummary, Listing, MarketOverview } from '../types'
import { ListingCard } from './ListingCard'

interface DashboardProps {
  listings: Listing[]
  market: MarketOverview | null
  inventory: InventorySummary | null
  loading: boolean
  onAskQuestion: (question: string) => void
}

function StatCard({
  label,
  value,
  sub,
  icon: Icon,
  accent,
}: {
  label: string
  value: string
  sub?: string
  icon: typeof Home
  accent: string
}) {
  return (
    <div className="stat-card">
      <div className="flex items-center justify-between mb-3">
        <span className="text-xs text-slate-500 uppercase tracking-wider">{label}</span>
        <div className={`w-8 h-8 rounded-lg flex items-center justify-center ${accent}`}>
          <Icon className="w-4 h-4" />
        </div>
      </div>
      <p className="text-2xl font-bold text-white">{value}</p>
      {sub && <p className="text-xs text-slate-500 mt-1">{sub}</p>}
    </div>
  )
}

function formatVolume(n: number) {
  if (n >= 1_000_000) return `$${(n / 1_000_000).toFixed(1)}M`
  return `$${(n / 1000).toFixed(0)}k`
}

export function Dashboard({
  listings,
  market,
  inventory,
  loading,
  onAskQuestion,
}: DashboardProps) {
  if (loading) {
    return (
      <div className="flex items-center justify-center h-full">
        <div className="flex flex-col items-center gap-3">
          <div className="w-8 h-8 border-2 border-brand-500 border-t-transparent rounded-full animate-spin" />
          <p className="text-sm text-slate-500">Loading listings...</p>
        </div>
      </div>
    )
  }

  const m = market?.market
  const snap = market?.snapshot
  const summary = inventory?.summary

  return (
    <div className="p-8 space-y-8 overflow-y-auto h-full">
      <div>
        <h2 className="text-2xl font-bold text-white">Active Inventory</h2>
        <p className="text-slate-500 mt-1">
          Agent copilot · comps, pricing, buyer matching
          {summary?.data_source ? ` · source: ${summary.data_source}` : ''}
        </p>
      </div>

      <div className="grid grid-cols-1 md:grid-cols-2 xl:grid-cols-4 gap-4">
        <StatCard
          label="Active Sales"
          value={String(summary?.active_sales ?? listings.length)}
          sub={`${summary?.pending ?? 0} pending`}
          icon={Home}
          accent="bg-brand-500/10 text-brand-400"
        />
        <StatCard
          label="List Volume"
          value={formatVolume(summary?.total_active_list_volume ?? 0)}
          sub={`Avg DOM ${summary?.avg_days_on_market ?? '—'}`}
          icon={DollarSign}
          accent="bg-emerald-500/10 text-emerald-400"
        />
        <StatCard
          label="Market Temp"
          value={m?.market_temperature ?? '—'}
          sub={m ? `Median $${(m.median_list_price / 1000).toFixed(0)}k` : undefined}
          icon={Thermometer}
          accent="bg-violet-500/10 text-violet-400"
        />
        <StatCard
          label="Stale (30d+)"
          value={String(snap?.stale_listings_30d_plus ?? 0)}
          sub={`${snap?.fresh_listings_10d_or_less ?? 0} fresh ≤10d`}
          icon={Clock}
          accent="bg-amber-500/10 text-amber-400"
        />
      </div>

      {m?.notes && (
        <div className="glass-panel p-5 flex gap-3">
          <Lightbulb className="w-5 h-5 text-amber-400 shrink-0" />
          <div>
            <p className="text-sm font-medium text-slate-200">Market note — {m.city}</p>
            <p className="text-xs text-slate-500 mt-1">{m.notes}</p>
            <p className="text-xs text-brand-400/70 mt-2">
              YoY price change: {m.price_change_yoy}% · {m.months_of_inventory} months inventory
            </p>
          </div>
        </div>
      )}

      {(snap?.stale_listings_30d_plus ?? 0) > 0 && (
        <div className="glass-panel p-5">
          <div className="flex items-center gap-2 mb-3">
            <AlertTriangle className="w-5 h-5 text-amber-400" />
            <h3 className="font-semibold text-white">Seller outreach opportunities</h3>
          </div>
          <p className="text-sm text-slate-400 mb-3">
            {snap!.stale_ids.join(', ')} have been on market 30+ days.
          </p>
          <button
            onClick={() => onAskQuestion('Which listings are stale and need price cuts?')}
            className="text-xs px-3 py-2 rounded-lg bg-brand-500/10 text-brand-400 border border-brand-500/20 hover:bg-brand-500/20"
          >
            Ask copilot for outreach scripts →
          </button>
        </div>
      )}

      <div>
        <div className="flex items-center justify-between mb-4">
          <h3 className="font-semibold text-white flex items-center gap-2">
            <TrendingUp className="w-4 h-4 text-brand-400" />
            Listings
          </h3>
        </div>
        <div className="grid grid-cols-1 md:grid-cols-2 gap-4">
          {listings.map((l) => (
            <ListingCard key={l.id} listing={l} onAsk={onAskQuestion} />
          ))}
        </div>
      </div>
    </div>
  )
}
