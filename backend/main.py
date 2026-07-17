"""FastAPI backend for the Real Estate AI Agent."""

import os
import sys
from typing import Any, Dict, List, Optional

from dotenv import load_dotenv
from fastapi import FastAPI, HTTPException, Query
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel, Field

_ROOT = os.path.join(os.path.dirname(__file__), "..")
load_dotenv(os.path.join(_ROOT, ".env"))

sys.path.insert(0, os.path.join(_ROOT, "src"))

from agents.facility_agent import FacilityAgent
from data.listings_data import get_all_listings, get_market_stats_local
from data.rentcast_client import has_rentcast_key
from tools.real_estate_tools import (
    execute_tool,
    get_inventory_summary,
    get_market_overview,
    search_listings,
)
from tools.tool_schemas import get_tool_schemas

app = FastAPI(
    title="Agentic Real Estate AI",
    description="AI assistant for real estate agents — listings, comps, pricing, buyer matching",
    version="3.0.0",
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=os.getenv("CORS_ORIGINS", "http://localhost:5173,http://localhost:3000").split(","),
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Force agent singleton to rebuild after code changes
_agent: Optional[FacilityAgent] = None


def get_agent() -> FacilityAgent:
    global _agent
    # Recreate if module was reloaded; always use fresh settings from env
    if _agent is None:
        _agent = FacilityAgent(verbose=False)
    return _agent


def reset_agent() -> None:
    global _agent
    _agent = None


class ChatMessage(BaseModel):
    role: str
    content: str


class ChatRequest(BaseModel):
    message: str = Field(..., min_length=1, max_length=2000)
    history: List[ChatMessage] = Field(default_factory=list)


class ChatResponse(BaseModel):
    response: str
    plan: Dict[str, Any]
    tool_executions: List[Dict[str, Any]]
    analysis: Dict[str, Any]
    metadata: Dict[str, Any]


@app.get("/api/health")
def health_check():
    return {
        "status": "ok",
        "model": os.getenv("OLLAMA_MODEL", "mistral"),
        "llm_planning": os.getenv("USE_LLM_PLANNING", "true"),
        "data_source": "rentcast" if has_rentcast_key() else "mock",
        "product": "real_estate_agent",
    }


@app.get("/api/tools")
def list_tools():
    return {"tools": get_tool_schemas()}


@app.get("/api/listings")
def list_listings(
    city: Optional[str] = None,
    listing_type: str = "sale",
    status: str = "Active",
    max_price: Optional[float] = None,
    min_beds: Optional[float] = None,
):
    if city or max_price or min_beds:
        result = search_listings(
            city=city or "Toronto",
            listing_type=listing_type,
            max_price=max_price,
            min_beds=min_beds,
        )
        listings = [
            l for l in result.get("listings", [])
            if not status or l.get("status") == status
        ]
        return {"listings": listings, "source": result.get("source", "mock")}

    listings = get_all_listings()
    if status:
        listings = [l for l in listings if l.get("status") == status]
    if listing_type:
        listings = [l for l in listings if l.get("listing_type") == listing_type]
    return {"listings": listings, "source": "rentcast" if has_rentcast_key() else "mock"}


@app.get("/api/market")
def market(city: str = Query("Toronto")):
    return get_market_overview(city)


@app.get("/api/inventory")
def inventory():
    return get_inventory_summary()


# Back-compat aliases used by older frontend code
@app.get("/api/buildings")
def buildings_compat():
    listings = [l for l in get_all_listings() if l["status"] == "Active" and l["listing_type"] == "sale"]
    return {
        "buildings": [
            {
                "name": f"{l['address']}",
                "location": f"{l['neighborhood']}, {l['city']}",
                "address": l["address"],
                "total_sqft": l["sqft"],
                "floors": 1,
                "occupancy_rate": max(0, 100 - l["days_on_market"]),
                "occupied_desks": l["beds"],
                "total_desks": l["beds"],
                "available_desks": 0,
                "quarterly_cost": l["price"],
                "cost_per_sqft": l["price_per_sqft"],
                "amenities": l.get("features", []),
                "listing_id": l["id"],
                "days_on_market": l["days_on_market"],
                "beds": l["beds"],
                "baths": l["baths"],
                "property_type": l["property_type"],
                "status": l["status"],
            }
            for l in listings
        ]
    }


@app.get("/api/portfolio")
def portfolio_compat():
    inv = get_inventory_summary()
    market = get_market_stats_local("Toronto")
    summary = inv["summary"]
    return {
        "success": True,
        "portfolio_summary": {
            "total_buildings": summary["active_sales"],
            "total_capacity": summary["active_sales"],
            "total_occupied": summary["pending"],
            "total_available": summary["active_sales"],
            "overall_occupancy_rate": summary["avg_days_on_market"],
            "total_quarterly_costs": summary["total_active_list_volume"],
            "cost_per_desk": market.get("avg_price_per_sqft", 0),
        },
        "building_summaries": [
            {
                "building": l["id"],
                "location": l["neighborhood"],
                "occupancy_rate": l["days_on_market"],
                "quarterly_cost": l["price"],
                "available": l["beds"],
            }
            for l in inv.get("active_listings", [])
        ],
        "recommendations": [
            {
                "recommendation": f"Market is {market.get('market_temperature')}",
                "reason": market.get("notes", ""),
                "action": "Review stale listings for price adjustments",
            }
        ],
        "inventory": inv,
        "market": market,
    }


@app.post("/api/chat", response_model=ChatResponse)
def chat(request: ChatRequest):
    agent = get_agent()
    history = [{"role": m.role, "content": m.content} for m in request.history]
    try:
        result = agent.process_query(request.message, history)
        return ChatResponse(**result.to_dict())
    except Exception as exc:
        raise HTTPException(status_code=500, detail=str(exc)) from exc


@app.post("/api/tools/{tool_name}")
def run_tool(tool_name: str, params: Dict[str, Any] = None):
    return execute_tool(tool_name, **(params or {}))
