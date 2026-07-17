"""Real estate agent tools for listing search, comps, pricing, and client matching."""

from typing import Any, Dict, List, Optional

from data.listings_data import (
    find_comps_local,
    get_all_listings,
    get_listing_by_id,
    get_market_stats_local,
    search_listings_local,
)
from data.rentcast_client import (
    has_rentcast_key,
    search_rental_listings,
    search_sale_listings,
)


def search_listings(
    city: str = "Toronto",
    listing_type: str = "sale",
    min_price: Optional[float] = None,
    max_price: Optional[float] = None,
    min_beds: Optional[float] = None,
    property_type: Optional[str] = None,
    max_dom: Optional[int] = None,
    neighborhood: Optional[str] = None,
    state: str = "ON",
) -> Dict[str, Any]:
    """Search active sale or rental listings by filters."""
    source = "mock"

    if has_rentcast_key() and state and len(state) == 2 and state.upper() != "ON":
        try:
            if listing_type == "rent":
                results = search_rental_listings(city=city, state=state.upper())
            else:
                results = search_sale_listings(city=city, state=state.upper())
            source = "rentcast"
            # Apply local filters on normalized results
            filtered = []
            for listing in results:
                if min_price is not None and listing["price"] < min_price:
                    continue
                if max_price is not None and listing["price"] > max_price:
                    continue
                if min_beds is not None and listing["beds"] < min_beds:
                    continue
                if property_type and property_type.lower() not in str(listing["property_type"]).lower():
                    continue
                if max_dom is not None and listing["days_on_market"] > max_dom:
                    continue
                filtered.append(listing)
            results = filtered
        except Exception as exc:
            results = search_listings_local(
                city=city,
                listing_type=listing_type,
                min_price=min_price,
                max_price=max_price,
                min_beds=min_beds,
                property_type=property_type,
                max_dom=max_dom,
                neighborhood=neighborhood,
            )
            source = f"mock_fallback ({exc})"
    else:
        results = search_listings_local(
            city=city,
            listing_type=listing_type,
            min_price=min_price,
            max_price=max_price,
            min_beds=min_beds,
            property_type=property_type,
            max_dom=max_dom,
            neighborhood=neighborhood,
        )

    return {
        "success": True,
        "source": source,
        "count": len(results),
        "filters": {
            "city": city,
            "listing_type": listing_type,
            "min_price": min_price,
            "max_price": max_price,
            "min_beds": min_beds,
            "property_type": property_type,
            "max_dom": max_dom,
            "neighborhood": neighborhood,
        },
        "listings": results,
    }


def get_listing_details(listing_id: str) -> Dict[str, Any]:
    """Get full details for a specific listing ID."""
    listing = get_listing_by_id(listing_id)
    if not listing:
        return {
            "success": False,
            "error": f"Listing '{listing_id}' not found",
            "available_ids": [l["id"] for l in get_all_listings()],
        }
    return {"success": True, "listing": listing}


def find_comparable_listings(listing_id: str, limit: int = 5) -> Dict[str, Any]:
    """Find comparable listings and suggest a list price from comps."""
    result = find_comps_local(listing_id, limit=limit)
    if "error" in result:
        return {"success": False, "error": result["error"]}
    return {"success": True, **result}


def get_market_overview(city: str = "Toronto") -> Dict[str, Any]:
    """Get market temperature, median prices, and inventory for a city."""
    stats = get_market_stats_local(city)
    active = search_listings_local(city=city, status="Active")
    stale = [l for l in active if l["days_on_market"] >= 30]
    hot = [l for l in active if l["days_on_market"] <= 10]

    return {
        "success": True,
        "market": stats,
        "snapshot": {
            "active_in_inventory": len(active),
            "stale_listings_30d_plus": len(stale),
            "fresh_listings_10d_or_less": len(hot),
            "stale_ids": [l["id"] for l in stale],
            "fresh_ids": [l["id"] for l in hot],
        },
    }


def estimate_listing_strategy(listing_id: str) -> Dict[str, Any]:
    """Recommend pricing / marketing strategy for a listing based on comps and DOM."""
    comps = find_comps_local(listing_id)
    if "error" in comps:
        return {"success": False, "error": comps["error"]}

    subject = comps["subject"]
    suggested = comps["suggested_list_price"]
    delta_pct = comps["subject_vs_suggested_pct"]
    dom = subject["days_on_market"]

    if delta_pct > 5:
        pricing = "Likely overpriced vs comps — consider a price reduction"
    elif delta_pct < -5:
        pricing = "Priced below comps — strong buyer opportunity or room to list higher"
    else:
        pricing = "Priced in line with comps"

    if dom >= 45:
        action = "Reposition: refresh photos, adjust price, and re-market as reduced"
    elif dom >= 30:
        action = "Review feedback; prepare a modest price adjustment if showings slow"
    elif dom <= 7:
        action = "Fresh listing — monitor showings and offers closely"
    else:
        action = "Continue active marketing; schedule weekend open house if traffic soft"

    return {
        "success": True,
        "listing_id": listing_id,
        "list_price": subject["price"],
        "suggested_list_price": suggested,
        "vs_comps_pct": delta_pct,
        "days_on_market": dom,
        "pricing_assessment": pricing,
        "recommended_action": action,
        "comp_count": len(comps["comps"]),
        "avg_comp_pps": comps["avg_comp_price_per_sqft"],
    }


def match_buyer_criteria(
    max_price: float,
    min_beds: float = 2,
    city: str = "Toronto",
    property_type: Optional[str] = None,
    prefer_low_dom: bool = True,
) -> Dict[str, Any]:
    """Match active listings to a buyer's budget and must-haves."""
    results = search_listings_local(
        city=city,
        listing_type="sale",
        max_price=max_price,
        min_beds=min_beds,
        property_type=property_type,
        status="Active",
    )

    scored = []
    for listing in results:
        score = 50
        # Prefer under budget with room for negotiation
        budget_room = (max_price - listing["price"]) / max_price
        score += min(25, budget_room * 50)
        if prefer_low_dom:
            score += max(0, 15 - listing["days_on_market"] / 3)
        if listing.get("estimated_value") and listing["price"] <= listing["estimated_value"]:
            score += 10
        scored.append({**listing, "match_score": round(score, 1)})

    scored.sort(key=lambda x: x["match_score"], reverse=True)

    return {
        "success": True,
        "criteria": {
            "max_price": max_price,
            "min_beds": min_beds,
            "city": city,
            "property_type": property_type,
        },
        "match_count": len(scored),
        "matches": scored[:8],
    }


def find_stale_listings(min_dom: int = 30, city: str = "Toronto") -> Dict[str, Any]:
    """Find listings sitting on market — good for seller outreach / price-cut conversations."""
    listings = search_listings_local(city=city, status="Active")
    stale = [l for l in listings if l["days_on_market"] >= min_dom]
    stale.sort(key=lambda x: x["days_on_market"], reverse=True)

    recommendations = []
    for listing in stale:
        recommendations.append({
            "listing_id": listing["id"],
            "address": listing["address"],
            "days_on_market": listing["days_on_market"],
            "price": listing["price"],
            "talking_point": (
                f"{listing['address']} has been live {listing['days_on_market']} days — "
                "offer a free CMA and pricing strategy consult."
            ),
        })

    return {
        "success": True,
        "min_dom": min_dom,
        "city": city,
        "count": len(stale),
        "listings": stale,
        "outreach_ideas": recommendations,
    }


def get_inventory_summary() -> Dict[str, Any]:
    """Portfolio-style summary of the agent's active inventory."""
    listings = get_all_listings()
    active = [l for l in listings if l["status"] == "Active" and l["listing_type"] == "sale"]
    pending = [l for l in listings if l["status"] == "Pending"]
    rentals = [l for l in listings if l["listing_type"] == "rent" and l["status"] == "Active"]

    total_value = sum(l["price"] for l in active)
    avg_dom = round(sum(l["days_on_market"] for l in active) / len(active), 1) if active else 0

    by_agent: Dict[str, int] = {}
    for listing in active:
        by_agent[listing["agent"]] = by_agent.get(listing["agent"], 0) + 1

    return {
        "success": True,
        "summary": {
            "active_sales": len(active),
            "pending": len(pending),
            "active_rentals": len(rentals),
            "total_active_list_volume": total_value,
            "avg_days_on_market": avg_dom,
            "listings_by_agent": by_agent,
            "data_source": "rentcast" if has_rentcast_key() else "mock",
        },
        "active_listings": active,
        "pending_listings": pending,
    }


AVAILABLE_TOOLS = {
    "search_listings": {
        "function": search_listings,
        "description": "Search active sale or rental listings by city, price, beds, type, DOM, neighborhood",
        "parameters": ["city", "listing_type", "min_price", "max_price", "min_beds", "property_type", "max_dom", "neighborhood", "state"],
    },
    "get_listing_details": {
        "function": get_listing_details,
        "description": "Get full details for a listing by ID (e.g. LST-1001)",
        "parameters": ["listing_id"],
    },
    "find_comparable_listings": {
        "function": find_comparable_listings,
        "description": "Find comps for a listing and compute suggested list price",
        "parameters": ["listing_id", "limit"],
    },
    "get_market_overview": {
        "function": get_market_overview,
        "description": "Market temperature, medians, inventory, and stale/fresh snapshot for a city",
        "parameters": ["city"],
    },
    "estimate_listing_strategy": {
        "function": estimate_listing_strategy,
        "description": "Pricing and marketing strategy recommendation for a listing",
        "parameters": ["listing_id"],
    },
    "match_buyer_criteria": {
        "function": match_buyer_criteria,
        "description": "Match active listings to a buyer's max price, beds, city, and property type",
        "parameters": ["max_price", "min_beds", "city", "property_type", "prefer_low_dom"],
    },
    "find_stale_listings": {
        "function": find_stale_listings,
        "description": "Find long-DOM listings for seller outreach and price-cut conversations",
        "parameters": ["min_dom", "city"],
    },
    "get_inventory_summary": {
        "function": get_inventory_summary,
        "description": "Summary of brokerage inventory: volume, DOM, agents, pending",
        "parameters": [],
    },
}


def get_available_tools() -> List[str]:
    return list(AVAILABLE_TOOLS.keys())


def get_tool_description(tool_name: str) -> str:
    if tool_name in AVAILABLE_TOOLS:
        return AVAILABLE_TOOLS[tool_name]["description"]
    return f"Tool '{tool_name}' not found"


def execute_tool(tool_name: str, **kwargs) -> Dict[str, Any]:
    if tool_name not in AVAILABLE_TOOLS:
        return {
            "success": False,
            "error": f"Tool '{tool_name}' not found",
            "available_tools": get_available_tools(),
        }
    try:
        # Drop None values so defaults apply
        clean = {k: v for k, v in kwargs.items() if v is not None}
        return AVAILABLE_TOOLS[tool_name]["function"](**clean)
    except Exception as e:
        return {"success": False, "error": f"Error executing tool: {str(e)}"}
