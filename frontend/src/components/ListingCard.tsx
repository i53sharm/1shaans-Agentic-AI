import { BedDouble, Bath, Clock, MapPin } from 'lucide-react'
import type { Listing } from '../types'

interface ListingCardProps {
  listing: Listing
  onAsk?: (question: string) => void
}

function formatPrice(price: number, listingType: string) {
  if (listingType === 'rent') {
    return `$${price.toLocaleString()}/mo`
  }
  if (price >= 1_000_000) {
    return `$${(price / 1_000_000).toFixed(2)}M`
  }
  return `$${(price / 1000).toFixed(0)}k`
}

function domTone(dom: number) {
  if (dom <= 10) return 'text-emerald-400 bg-emerald-400/10'
  if (dom <= 30) return 'text-brand-400 bg-brand-400/10'
  return 'text-amber-400 bg-amber-400/10'
}

export function ListingCard({ listing, onAsk }: ListingCardProps) {
  return (
    <div className="stat-card group animate-fade-in">
      <div className="flex items-start justify-between mb-3">
        <div>
          <p className="text-[11px] font-mono text-brand-400/80">{listing.id}</p>
          <h3 className="font-semibold text-white mt-0.5">{listing.address}</h3>
          <div className="flex items-center gap-1 text-xs text-slate-500 mt-1">
            <MapPin className="w-3 h-3" />
            {listing.neighborhood}, {listing.city}
          </div>
        </div>
        <div className="text-right">
          <p className="text-lg font-bold text-white">
            {formatPrice(listing.price, listing.listing_type)}
          </p>
          <span className={`inline-block mt-1 px-2 py-0.5 rounded-md text-[10px] font-medium ${domTone(listing.days_on_market)}`}>
            {listing.days_on_market} DOM
          </span>
        </div>
      </div>

      <div className="flex items-center gap-4 text-xs text-slate-400 mb-4">
        <span className="flex items-center gap-1">
          <BedDouble className="w-3.5 h-3.5" /> {listing.beds} bd
        </span>
        <span className="flex items-center gap-1">
          <Bath className="w-3.5 h-3.5" /> {listing.baths} ba
        </span>
        <span>{listing.sqft.toLocaleString()} sqft</span>
        <span className="text-slate-600">{listing.property_type}</span>
      </div>

      <p className="text-xs text-slate-500 line-clamp-2 mb-4">{listing.description}</p>

      <div className="flex items-center justify-between text-[11px] text-slate-600">
        <span className="flex items-center gap-1">
          <Clock className="w-3 h-3" /> {listing.agent}
        </span>
        <span>${listing.price_per_sqft}/sqft</span>
      </div>

      {onAsk && (
        <div className="mt-3 flex gap-2 opacity-0 group-hover:opacity-100 transition-opacity">
          <button
            onClick={() => onAsk(`Tell me about ${listing.id}`)}
            className="flex-1 text-xs py-2 rounded-lg border border-slate-800 text-slate-400 hover:text-brand-400 hover:border-brand-500/30"
          >
            Details
          </button>
          <button
            onClick={() => onAsk(`Run comps and pricing strategy for ${listing.id}`)}
            className="flex-1 text-xs py-2 rounded-lg border border-slate-800 text-slate-400 hover:text-brand-400 hover:border-brand-500/30"
          >
            Comps / CMA
          </button>
        </div>
      )}
    </div>
  )
}
