"""JSON schemas for real estate agent tools."""

from typing import Any, Dict, List

TOOL_SCHEMAS: List[Dict[str, Any]] = [
    {
        "name": "search_listings",
        "description": "Search active sale or rental listings by filters",
        "parameters": {
            "type": "object",
            "properties": {
                "city": {"type": "string", "default": "Toronto"},
                "listing_type": {"type": "string", "enum": ["sale", "rent"], "default": "sale"},
                "min_price": {"type": "number"},
                "max_price": {"type": "number"},
                "min_beds": {"type": "number"},
                "property_type": {"type": "string"},
                "max_dom": {"type": "integer", "description": "Max days on market"},
                "neighborhood": {"type": "string"},
                "state": {"type": "string", "default": "ON", "description": "Use US state code for RentCast live data"},
            },
        },
    },
    {
        "name": "get_listing_details",
        "description": "Get full details for a listing by ID",
        "parameters": {
            "type": "object",
            "properties": {
                "listing_id": {"type": "string", "description": "e.g. LST-1001"},
            },
            "required": ["listing_id"],
        },
    },
    {
        "name": "find_comparable_listings",
        "description": "Find comps and suggested list price for a listing",
        "parameters": {
            "type": "object",
            "properties": {
                "listing_id": {"type": "string"},
                "limit": {"type": "integer", "default": 5},
            },
            "required": ["listing_id"],
        },
    },
    {
        "name": "get_market_overview",
        "description": "Market temperature and inventory snapshot for a city",
        "parameters": {
            "type": "object",
            "properties": {"city": {"type": "string", "default": "Toronto"}},
        },
    },
    {
        "name": "estimate_listing_strategy",
        "description": "Pricing and marketing strategy for a listing",
        "parameters": {
            "type": "object",
            "properties": {"listing_id": {"type": "string"}},
            "required": ["listing_id"],
        },
    },
    {
        "name": "match_buyer_criteria",
        "description": "Match listings to a buyer's budget and must-haves",
        "parameters": {
            "type": "object",
            "properties": {
                "max_price": {"type": "number"},
                "min_beds": {"type": "number", "default": 2},
                "city": {"type": "string", "default": "Toronto"},
                "property_type": {"type": "string"},
                "prefer_low_dom": {"type": "boolean", "default": True},
            },
            "required": ["max_price"],
        },
    },
    {
        "name": "find_stale_listings",
        "description": "Find long-DOM listings for seller outreach",
        "parameters": {
            "type": "object",
            "properties": {
                "min_dom": {"type": "integer", "default": 30},
                "city": {"type": "string", "default": "Toronto"},
            },
        },
    },
    {
        "name": "get_inventory_summary",
        "description": "Summary of brokerage listing inventory",
        "parameters": {"type": "object", "properties": {}},
    },
]


def get_tool_schemas() -> List[Dict[str, Any]]:
    return TOOL_SCHEMAS


def format_tools_for_prompt() -> str:
    lines = []
    for schema in TOOL_SCHEMAS:
        params = schema["parameters"].get("properties", {})
        param_names = list(params.keys()) or ["none"]
        lines.append(f"- {schema['name']}: {schema['description']}")
        lines.append(f"  Parameters: {', '.join(param_names)}")
    return "\n".join(lines)
