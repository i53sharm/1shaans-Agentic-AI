"""
Mock active listing inventory for the real estate agent assistant.

Used when RENTCAST_API_KEY is not set. Shaped like typical MLS / RentCast fields
so the same tools work for mock and live data.
"""

from typing import Any, Dict, List, Optional

LISTINGS: List[Dict[str, Any]] = [
    {
        "id": "LST-1001",
        "status": "Active",
        "listing_type": "sale",
        "address": "142 Maple Avenue",
        "city": "Toronto",
        "state": "ON",
        "zip": "M4W 1A1",
        "neighborhood": "Rosedale",
        "price": 1895000,
        "beds": 4,
        "baths": 3.5,
        "sqft": 2850,
        "lot_sqft": 4200,
        "year_built": 1928,
        "property_type": "Single Family",
        "days_on_market": 12,
        "list_date": "2026-07-04",
        "hoa": 0,
        "garage": 2,
        "description": "Renovated Rosedale home with chef's kitchen and private garden.",
        "features": ["Hardwood", "Fireplace", "Garden", "Finished Basement"],
        "agent": "Sarah Chen",
        "brokerage": "Century 21 Demo Realty",
        "latitude": 43.6780,
        "longitude": -79.3770,
        "price_per_sqft": 665,
        "estimated_value": 1920000,
        "rent_estimate": 6200,
    },
    {
        "id": "LST-1002",
        "status": "Active",
        "listing_type": "sale",
        "address": "88 Harbour Street #2104",
        "city": "Toronto",
        "state": "ON",
        "zip": "M5J 0C3",
        "neighborhood": "Harbourfront",
        "price": 849000,
        "beds": 2,
        "baths": 2.0,
        "sqft": 980,
        "lot_sqft": 0,
        "year_built": 2018,
        "property_type": "Condo",
        "days_on_market": 28,
        "list_date": "2026-06-18",
        "hoa": 685,
        "garage": 1,
        "description": "Lake-view condo with concierge and rooftop amenities.",
        "features": ["Lake View", "Concierge", "Gym", "Balcony"],
        "agent": "Marcus Reid",
        "brokerage": "Century 21 Demo Realty",
        "latitude": 43.6410,
        "longitude": -79.3780,
        "price_per_sqft": 866,
        "estimated_value": 825000,
        "rent_estimate": 3100,
    },
    {
        "id": "LST-1003",
        "status": "Active",
        "listing_type": "sale",
        "address": "55 Distillery Lane",
        "city": "Toronto",
        "state": "ON",
        "zip": "M5A 3C4",
        "neighborhood": "Distillery District",
        "price": 1125000,
        "beds": 3,
        "baths": 2.5,
        "sqft": 1650,
        "lot_sqft": 0,
        "year_built": 2015,
        "property_type": "Townhouse",
        "days_on_market": 7,
        "list_date": "2026-07-09",
        "hoa": 420,
        "garage": 1,
        "description": "Modern townhouse steps from cafes and transit.",
        "features": ["Rooftop Terrace", "Smart Home", "Near Transit"],
        "agent": "Priya Nair",
        "brokerage": "Century 21 Demo Realty",
        "latitude": 43.6503,
        "longitude": -79.3595,
        "price_per_sqft": 682,
        "estimated_value": 1140000,
        "rent_estimate": 4200,
    },
    {
        "id": "LST-1004",
        "status": "Active",
        "listing_type": "sale",
        "address": "310 Yonge Street #1502",
        "city": "Toronto",
        "state": "ON",
        "zip": "M5B 1R8",
        "neighborhood": "Downtown",
        "price": 629000,
        "beds": 1,
        "baths": 1.0,
        "sqft": 620,
        "lot_sqft": 0,
        "year_built": 2020,
        "property_type": "Condo",
        "days_on_market": 45,
        "list_date": "2026-06-01",
        "hoa": 510,
        "garage": 0,
        "description": "Bright downtown studio-loft near Eaton Centre. Price reduced.",
        "features": ["Floor-to-Ceiling Windows", "Near Transit", "Pet Friendly"],
        "agent": "Marcus Reid",
        "brokerage": "Century 21 Demo Realty",
        "latitude": 43.6560,
        "longitude": -79.3800,
        "price_per_sqft": 1015,
        "estimated_value": 605000,
        "rent_estimate": 2400,
    },
    {
        "id": "LST-1005",
        "status": "Active",
        "listing_type": "sale",
        "address": "27 Glenayr Road",
        "city": "Toronto",
        "state": "ON",
        "zip": "M5P 3B9",
        "neighborhood": "Forest Hill",
        "price": 3250000,
        "beds": 5,
        "baths": 5.0,
        "sqft": 4200,
        "lot_sqft": 6500,
        "year_built": 1935,
        "property_type": "Single Family",
        "days_on_market": 19,
        "list_date": "2026-06-27",
        "hoa": 0,
        "garage": 2,
        "description": "Forest Hill estate with coach house and heated pool.",
        "features": ["Pool", "Coach House", "Wine Cellar", "Home Office"],
        "agent": "Sarah Chen",
        "brokerage": "Century 21 Demo Realty",
        "latitude": 43.6900,
        "longitude": -79.4150,
        "price_per_sqft": 774,
        "estimated_value": 3180000,
        "rent_estimate": 9800,
    },
    {
        "id": "LST-1006",
        "status": "Active",
        "listing_type": "sale",
        "address": "901 Queen Street West #608",
        "city": "Toronto",
        "state": "ON",
        "zip": "M6J 1G5",
        "neighborhood": "Queen West",
        "price": 749000,
        "beds": 2,
        "baths": 2.0,
        "sqft": 890,
        "lot_sqft": 0,
        "year_built": 2012,
        "property_type": "Condo",
        "days_on_market": 33,
        "list_date": "2026-06-13",
        "hoa": 590,
        "garage": 1,
        "description": "Queen West loft with exposed brick and industrial finishes.",
        "features": ["Exposed Brick", "High Ceilings", "Walk Score 98"],
        "agent": "Priya Nair",
        "brokerage": "Century 21 Demo Realty",
        "latitude": 43.6445,
        "longitude": -79.4120,
        "price_per_sqft": 842,
        "estimated_value": 735000,
        "rent_estimate": 2900,
    },
    {
        "id": "LST-1007",
        "status": "Active",
        "listing_type": "sale",
        "address": "14 Brookfield Road",
        "city": "Oakville",
        "state": "ON",
        "zip": "L6J 2E2",
        "neighborhood": "Old Oakville",
        "price": 2150000,
        "beds": 4,
        "baths": 3.0,
        "sqft": 3100,
        "lot_sqft": 8000,
        "year_built": 2008,
        "property_type": "Single Family",
        "days_on_market": 5,
        "list_date": "2026-07-11",
        "hoa": 0,
        "garage": 2,
        "description": "Family home near top-rated schools and Lake Ontario.",
        "features": ["Near Schools", "Open Concept", "Deck", "Mudroom"],
        "agent": "James Okonkwo",
        "brokerage": "Century 21 Demo Realty",
        "latitude": 43.4500,
        "longitude": -79.6700,
        "price_per_sqft": 694,
        "estimated_value": 2200000,
        "rent_estimate": 5500,
    },
    {
        "id": "LST-1008",
        "status": "Active",
        "listing_type": "sale",
        "address": "2200 Lake Shore Blvd W #1205",
        "city": "Toronto",
        "state": "ON",
        "zip": "M8V 1A4",
        "neighborhood": "Mimico",
        "price": 589000,
        "beds": 2,
        "baths": 2.0,
        "sqft": 850,
        "lot_sqft": 0,
        "year_built": 2016,
        "property_type": "Condo",
        "days_on_market": 52,
        "list_date": "2026-05-25",
        "hoa": 475,
        "garage": 1,
        "description": "Waterfront condo with marina views. Motivated seller.",
        "features": ["Waterfront", "Pool", "Party Room"],
        "agent": "James Okonkwo",
        "brokerage": "Century 21 Demo Realty",
        "latitude": 43.6200,
        "longitude": -79.4800,
        "price_per_sqft": 693,
        "estimated_value": 560000,
        "rent_estimate": 2650,
    },
    {
        "id": "LST-1009",
        "status": "Active",
        "listing_type": "rent",
        "address": "77 Bloor Street West #1808",
        "city": "Toronto",
        "state": "ON",
        "zip": "M5S 1M2",
        "neighborhood": "Yorkville",
        "price": 3800,
        "beds": 2,
        "baths": 2.0,
        "sqft": 1050,
        "lot_sqft": 0,
        "year_built": 2019,
        "property_type": "Condo",
        "days_on_market": 9,
        "list_date": "2026-07-07",
        "hoa": 0,
        "garage": 1,
        "description": "Furnished Yorkville rental, walk to subway and shopping.",
        "features": ["Furnished", "Near Subway", "Balcony"],
        "agent": "Sarah Chen",
        "brokerage": "Century 21 Demo Realty",
        "latitude": 43.6700,
        "longitude": -79.3900,
        "price_per_sqft": 3.62,
        "estimated_value": 980000,
        "rent_estimate": 3800,
    },
    {
        "id": "LST-1010",
        "status": "Pending",
        "listing_type": "sale",
        "address": "5 Spadina Road",
        "city": "Toronto",
        "state": "ON",
        "zip": "M5R 2S9",
        "neighborhood": "The Annex",
        "price": 1599000,
        "beds": 3,
        "baths": 3.0,
        "sqft": 2100,
        "lot_sqft": 2800,
        "year_built": 1910,
        "property_type": "Semi-Detached",
        "days_on_market": 3,
        "list_date": "2026-07-13",
        "hoa": 0,
        "garage": 0,
        "description": "Annex Victorian under offer — comps still useful for pricing.",
        "features": ["Victorian", "Near U of T", "Original Millwork"],
        "agent": "Priya Nair",
        "brokerage": "Century 21 Demo Realty",
        "latitude": 43.6680,
        "longitude": -79.4030,
        "price_per_sqft": 761,
        "estimated_value": 1610000,
        "rent_estimate": 4800,
    },
]

MARKET_STATS: Dict[str, Dict[str, Any]] = {
    "Toronto": {
        "city": "Toronto",
        "state": "ON",
        "median_list_price": 899000,
        "median_sale_price": 875000,
        "avg_days_on_market": 24,
        "active_listings": 8,
        "months_of_inventory": 2.1,
        "price_change_yoy": -3.2,
        "avg_price_per_sqft": 782,
        "market_temperature": "Balanced",
        "notes": "Condo inventory elevated; detached still competitive in prime neighborhoods.",
    },
    "Oakville": {
        "city": "Oakville",
        "state": "ON",
        "median_list_price": 1450000,
        "median_sale_price": 1420000,
        "avg_days_on_market": 18,
        "active_listings": 1,
        "months_of_inventory": 1.4,
        "price_change_yoy": 1.5,
        "avg_price_per_sqft": 710,
        "market_temperature": "Seller-leaning",
        "notes": "Family homes near schools move quickly when priced to comps.",
    },
}


def get_all_listings(include_pending: bool = True) -> List[Dict[str, Any]]:
    if include_pending:
        return list(LISTINGS)
    return [l for l in LISTINGS if l["status"] == "Active"]


def get_listing_by_id(listing_id: str) -> Optional[Dict[str, Any]]:
    for listing in LISTINGS:
        if listing["id"].lower() == listing_id.lower():
            return listing
    return None


def search_listings_local(
    city: Optional[str] = None,
    listing_type: Optional[str] = None,
    min_price: Optional[float] = None,
    max_price: Optional[float] = None,
    min_beds: Optional[float] = None,
    max_beds: Optional[float] = None,
    property_type: Optional[str] = None,
    max_dom: Optional[int] = None,
    status: Optional[str] = "Active",
    neighborhood: Optional[str] = None,
) -> List[Dict[str, Any]]:
    results = []
    for listing in LISTINGS:
        if status and listing["status"].lower() != status.lower():
            continue
        if city and city.lower() not in listing["city"].lower():
            continue
        if listing_type and listing["listing_type"].lower() != listing_type.lower():
            continue
        if min_price is not None and listing["price"] < min_price:
            continue
        if max_price is not None and listing["price"] > max_price:
            continue
        if min_beds is not None and listing["beds"] < min_beds:
            continue
        if max_beds is not None and listing["beds"] > max_beds:
            continue
        if property_type and property_type.lower() not in listing["property_type"].lower():
            continue
        if max_dom is not None and listing["days_on_market"] > max_dom:
            continue
        if neighborhood and neighborhood.lower() not in listing["neighborhood"].lower():
            continue
        results.append(listing)
    return results


def get_market_stats_local(city: str = "Toronto") -> Dict[str, Any]:
    for key, stats in MARKET_STATS.items():
        if key.lower() == city.lower():
            return stats
    return MARKET_STATS["Toronto"]


def find_comps_local(listing_id: str, limit: int = 5) -> Dict[str, Any]:
    subject = get_listing_by_id(listing_id)
    if not subject:
        return {"error": f"Listing '{listing_id}' not found"}

    candidates = []
    for listing in LISTINGS:
        if listing["id"] == subject["id"]:
            continue
        if listing["listing_type"] != subject["listing_type"]:
            continue
        score = 0
        if listing["city"] == subject["city"]:
            score += 3
        if listing["neighborhood"] == subject["neighborhood"]:
            score += 4
        if listing["property_type"] == subject["property_type"]:
            score += 3
        bed_diff = abs(listing["beds"] - subject["beds"])
        score += max(0, 2 - bed_diff)
        sqft_diff = abs(listing["sqft"] - subject["sqft"]) / max(subject["sqft"], 1)
        score += max(0, 3 - sqft_diff * 10)
        candidates.append((score, listing))

    candidates.sort(key=lambda x: x[0], reverse=True)
    comps = [c[1] for c in candidates[:limit]]
    if comps:
        avg_pps = sum(c["price_per_sqft"] for c in comps) / len(comps)
        suggested = round(avg_pps * subject["sqft"])
    else:
        avg_pps = subject["price_per_sqft"]
        suggested = subject["price"]

    return {
        "subject": subject,
        "comps": comps,
        "avg_comp_price_per_sqft": round(avg_pps, 2),
        "suggested_list_price": suggested,
        "subject_vs_suggested_pct": round(
            ((subject["price"] - suggested) / suggested) * 100, 2
        )
        if suggested
        else 0,
    }
