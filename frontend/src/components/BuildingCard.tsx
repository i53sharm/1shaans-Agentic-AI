import { MapPin, Users, DollarSign } from 'lucide-react'
import type { Building } from '../types'

interface BuildingCardProps {
  building: Building
  onAsk?: (question: string) => void
}

function occupancyColor(rate: number): string {
  if (rate >= 85) return 'text-emerald-400 bg-emerald-400/10'
  if (rate >= 70) return 'text-brand-400 bg-brand-400/10'
  if (rate >= 50) return 'text-amber-400 bg-amber-400/10'
  return 'text-red-400 bg-red-400/10'
}

export function BuildingCard({ building, onAsk }: BuildingCardProps) {
  const occClass = occupancyColor(building.occupancy_rate)

  return (
    <div className="stat-card group animate-fade-in">
      <div className="flex items-start justify-between mb-4">
        <div>
          <h3 className="font-semibold text-white">{building.name}</h3>
          <div className="flex items-center gap-1 text-xs text-slate-500 mt-1">
            <MapPin className="w-3 h-3" />
            {building.location}
          </div>
        </div>
        <span className={`px-2.5 py-1 rounded-lg text-xs font-medium ${occClass}`}>
          {building.occupancy_rate}%
        </span>
      </div>

      <div className="grid grid-cols-2 gap-3 mb-4">
        <div className="bg-surface-950/50 rounded-lg p-3">
          <div className="flex items-center gap-1.5 text-xs text-slate-500 mb-1">
            <Users className="w-3 h-3" />
            Desks
          </div>
          <p className="text-sm font-medium">
            {building.occupied_desks}/{building.total_desks}
          </p>
        </div>
        <div className="bg-surface-950/50 rounded-lg p-3">
          <div className="flex items-center gap-1.5 text-xs text-slate-500 mb-1">
            <DollarSign className="w-3 h-3" />
            Q4 Cost
          </div>
          <p className="text-sm font-medium">
            ${(building.quarterly_cost / 1000).toFixed(0)}k
          </p>
        </div>
      </div>

      <div className="w-full bg-slate-800 rounded-full h-1.5 mb-4">
        <div
          className="bg-brand-500 h-1.5 rounded-full transition-all duration-500"
          style={{ width: `${building.occupancy_rate}%` }}
        />
      </div>

      {onAsk && (
        <button
          onClick={() => onAsk(`Tell me about ${building.name}`)}
          className="w-full text-xs text-slate-500 hover:text-brand-400 transition-colors opacity-0 group-hover:opacity-100"
        >
          Ask AI about this building →
        </button>
      )}
    </div>
  )
}
