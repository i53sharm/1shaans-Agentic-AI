"""
Optional live listing data via RentCast API.

Century 21 / MLS boards do not expose a public developer API. Brokers typically
access listings through a RESO Web API feed under a brokerage agreement.
RentCast is a practical alternative for active US listings, valuations, and
market stats when RENTCAST_API_KEY is set.

Docs: https://developers.rentcast.io/reference/introduction
"""

from __future__ import annotations

import os
from typing import Any, Dict, List, Optional

import requests

RENTCAST_BASE = "https://api.rentcast.io/v1"


def has_rentcast_key() -> bool:
    return bool(os.getenv("RENTCAST_API_KEY", "").strip())


def _headers() -> Dict[str, str]:
    return {
        "Accept": "application/json",
        "X-Api-Key": os.getenv("RENTCAST_API_KEY", "").strip(),
    }


def _normalize_listing(raw: Dict[str, Any], listing_type: str = "sale") -> Dict[str, Any]:
    address = raw.get("formattedAddress") or raw.get("addressLine1") or "Unknown"
    city = raw.get("city") or ""
    state = raw.get("state") or ""
    zip_code = raw.get("zipCode") or ""
    price = raw.get("price") or raw.get("listPrice") or 0
    sqft = raw.get("squareFootage") or raw.get("livingArea") or 0
    return {
        "id": raw.get("id") or raw.get("listingId") or f"RC-{hash(address) % 10_000_000}",
        "status": raw.get("status") or "Active",
        "listing_type": listing_type,
        "address": address,
        "city": city,
        "state": state,
        "zip": zip_code,
        "neighborhood": raw.get("county") or city,
        "price": price,
        "beds": raw.get("bedrooms") or 0,
        "baths": raw.get("bathrooms") or 0,
        "sqft": sqft,
        "lot_sqft": raw.get("lotSize") or 0,
        "year_built": raw.get("yearBuilt") or 0,
        "property_type": raw.get("propertyType") or "Unknown",
        "days_on_market": raw.get("daysOnMarket") or 0,
        "list_date": raw.get("listedDate") or "",
        "hoa": raw.get("hoa", {}).get("fee") if isinstance(raw.get("hoa"), dict) else 0,
        "garage": 0,
        "description": raw.get("description") or "",
        "features": [],
        "agent": (raw.get("listingAgent") or {}).get("name") if isinstance(raw.get("listingAgent"), dict) else "Unknown",
        "brokerage": (raw.get("listingOffice") or {}).get("name") if isinstance(raw.get("listingOffice"), dict) else "RentCast",
        "latitude": raw.get("latitude"),
        "longitude": raw.get("longitude"),
        "price_per_sqft": round(price / sqft, 2) if price and sqft else 0,
        "estimated_value": raw.get("estimatedValue") or price,
        "rent_estimate": raw.get("rentEstimate") or 0,
        "source": "rentcast",
        "raw": raw,
    }


def search_sale_listings(
    city: str,
    state: str,
    status: str = "Active",
    limit: int = 20,
    property_type: Optional[str] = None,
) -> List[Dict[str, Any]]:
    params: Dict[str, Any] = {
        "city": city,
        "state": state,
        "status": status,
        "limit": limit,
    }
    if property_type:
        params["propertyType"] = property_type

    response = requests.get(
        f"{RENTCAST_BASE}/listings/sale",
        headers=_headers(),
        params=params,
        timeout=30,
    )
    response.raise_for_status()
    data = response.json()
    items = data if isinstance(data, list) else data.get("listings") or data.get("data") or []
    return [_normalize_listing(item, "sale") for item in items]


def search_rental_listings(
    city: str,
    state: str,
    status: str = "Active",
    limit: int = 20,
) -> List[Dict[str, Any]]:
    params = {"city": city, "state": state, "status": status, "limit": limit}
    response = requests.get(
        f"{RENTCAST_BASE}/listings/rental",
        headers=_headers(),
        params=params,
        timeout=30,
    )
    response.raise_for_status()
    data = response.json()
    items = data if isinstance(data, list) else data.get("listings") or data.get("data") or []
    return [_normalize_listing(item, "rent") for item in items]


def get_market_data(zip_code: str) -> Dict[str, Any]:
    response = requests.get(
        f"{RENTCAST_BASE}/markets",
        headers=_headers(),
        params={"zipCode": zip_code},
        timeout=30,
    )
    response.raise_for_status()
    return response.json()


def get_value_estimate(address: str) -> Dict[str, Any]:
    response = requests.get(
        f"{RENTCAST_BASE}/avm/value",
        headers=_headers(),
        params={"address": address},
        timeout=30,
    )
    response.raise_for_status()
    return response.json()
