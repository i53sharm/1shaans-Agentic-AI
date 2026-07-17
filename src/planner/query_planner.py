"""Hybrid query planner for real estate agent questions."""

import json
import re
from typing import Any, Dict, List, Optional

LISTING_ID_RE = re.compile(r"\bLST-?\s*(\d{4})\b", re.IGNORECASE)

RE_KEYWORDS = [
    "listing", "listings", "home", "house", "condo", "property", "properties",
    "buyer", "seller", "comps", "comparable", "market", "price", "pricing",
    "dom", "days on market", "inventory", "bedroom", "bed", "bath", "rent",
    "sale", "cma", "neighborhood", "toronto", "oakville", "mls",
]


def extract_listing_id(question: str) -> Optional[str]:
    match = LISTING_ID_RE.search(question)
    if not match:
        return None
    return f"LST-{match.group(1)}"


def extract_price(question: str) -> Optional[float]:
    # $849k / $1.2M / 850000
    m = re.search(r"\$?\s*([\d,.]+)\s*([kKmM])?\b", question.replace(",", ""))
    if not m:
        return None
    num = float(m.group(1))
    suffix = (m.group(2) or "").lower()
    if suffix == "k":
        num *= 1_000
    elif suffix == "m":
        num *= 1_000_000
    # Ignore tiny numbers that are beds/DOM
    if num < 10_000:
        return None
    return num


def extract_beds(question: str) -> Optional[float]:
    m = re.search(r"(\d+)\s*[- ]?\s*(?:bed|beds|bedroom|bedrooms)\b", question.lower())
    if m:
        return float(m.group(1))
    return None


def extract_city(question: str) -> str:
    q = question.lower()
    for city in ["Oakville", "Mississauga", "Toronto"]:
        if city.lower() in q:
            return city
    return "Toronto"


def is_real_estate_question(question: str) -> bool:
    q = question.lower()
    if extract_listing_id(question):
        return True
    return any(k in q for k in RE_KEYWORDS)


def parse_llm_plan(plan_text: str) -> Optional[Dict[str, Any]]:
    text = plan_text.strip()
    if "```json" in text:
        text = text.split("```json")[1].split("```")[0]
    elif "```" in text:
        text = text.split("```")[1].split("```")[0]
    try:
        plan = json.loads(text.strip())
    except json.JSONDecodeError:
        match = re.search(r"\{[\s\S]*\}", text)
        if not match:
            return None
        try:
            plan = json.loads(match.group())
        except json.JSONDecodeError:
            return None
    if not isinstance(plan, dict):
        return None
    validated = []
    for step in plan.get("tool_sequence", []) or []:
        if isinstance(step, dict) and step.get("tool"):
            validated.append({
                "tool": step["tool"],
                "params": step.get("params") or {},
                "reason": step.get("reason", "Selected by LLM planner"),
            })
    plan["tool_sequence"] = validated
    return plan


def create_keyword_plan(question: str) -> Dict[str, Any]:
    q = question.lower()
    listing_id = extract_listing_id(question)
    city = extract_city(question)
    price = extract_price(question)
    beds = extract_beds(question)

    plan: Dict[str, Any] = {
        "understanding": question,
        "required_data": [],
        "tool_sequence": [],
        "analysis_needed": "Provide actionable real estate guidance",
        "planning_method": "keyword",
    }

    if not is_real_estate_question(question):
        plan["analysis_needed"] = (
            "Politely explain you help with real estate listings, comps, pricing, "
            "buyer matching, and market strategy."
        )
        return plan

    if any(w in q for w in ["inventory", "portfolio", "my listings", "brokerage", "pipeline"]):
        plan["tool_sequence"].append({
            "tool": "get_inventory_summary",
            "params": {},
            "reason": "Brokerage inventory overview",
        })
        return plan

    if any(w in q for w in ["stale", "sitting", "not selling", "long on market", "price cut", "outreach"]):
        plan["tool_sequence"].append({
            "tool": "find_stale_listings",
            "params": {"min_dom": 30, "city": city},
            "reason": "Find stale listings for outreach",
        })
        return plan

    if any(w in q for w in ["buyer", "client looking", "looking for", "under budget", "match", "show me homes"]):
        params: Dict[str, Any] = {
            "max_price": price or 1000000,
            "min_beds": beds or 2,
            "city": city,
        }
        if "condo" in q:
            params["property_type"] = "Condo"
        elif "town" in q:
            params["property_type"] = "Townhouse"
        elif "house" in q or "detached" in q or "family" in q:
            params["property_type"] = "Single Family"
        plan["tool_sequence"].append({
            "tool": "match_buyer_criteria",
            "params": params,
            "reason": "Match buyer criteria to inventory",
        })
        return plan

    if any(w in q for w in ["market", "inventory level", "temperature", "median", "how is the market"]):
        plan["tool_sequence"].append({
            "tool": "get_market_overview",
            "params": {"city": city},
            "reason": "Market overview",
        })
        return plan

    if listing_id and any(w in q for w in ["comp", "cma", "comparable", "worth", "price check"]):
        plan["tool_sequence"].append({
            "tool": "find_comparable_listings",
            "params": {"listing_id": listing_id},
            "reason": "Pull comps for listing",
        })
        plan["tool_sequence"].append({
            "tool": "estimate_listing_strategy",
            "params": {"listing_id": listing_id},
            "reason": "Pricing strategy from comps",
        })
        return plan

    if listing_id and any(w in q for w in ["strategy", "pricing", "reduce", "reduction", "overpriced", "underpriced"]):
        plan["tool_sequence"].append({
            "tool": "estimate_listing_strategy",
            "params": {"listing_id": listing_id},
            "reason": "Listing strategy recommendation",
        })
        return plan

    if listing_id:
        plan["tool_sequence"].append({
            "tool": "get_listing_details",
            "params": {"listing_id": listing_id},
            "reason": "Fetch listing details",
        })
        return plan

    if any(w in q for w in ["search", "find", "show", "listings", "homes", "condos", "available"]):
        params = {"city": city, "listing_type": "rent" if "rent" in q else "sale"}
        if price and ("under" in q or "below" in q or "max" in q or "budget" in q):
            params["max_price"] = price
        elif price:
            params["max_price"] = price
        if beds:
            params["min_beds"] = beds
        if "condo" in q:
            params["property_type"] = "Condo"
        if "stale" in q or "30 day" in q:
            params["max_dom"] = 999
        plan["tool_sequence"].append({
            "tool": "search_listings",
            "params": params,
            "reason": "Search listings with filters",
        })
        return plan

    # Default: market + inventory
    plan["tool_sequence"].append({
        "tool": "get_market_overview",
        "params": {"city": city},
        "reason": "Default market context",
    })
    plan["tool_sequence"].append({
        "tool": "get_inventory_summary",
        "params": {},
        "reason": "Inventory context",
    })
    return plan
