"""Smoke test real estate tools (no LLM required)."""

import sys
sys.path.append('src')

from tools.real_estate_tools import (
    execute_tool,
    search_listings,
    find_comparable_listings,
    match_buyer_criteria,
    find_stale_listings,
)
from planner.query_planner import create_keyword_plan

print("=== Real estate tools ===")
r = search_listings(city="Toronto", max_price=900000, min_beds=2, property_type="Condo")
assert r["success"] and r["count"] >= 1
print(f"Search: {r['count']} condos under 900k")

comps = find_comparable_listings("LST-1002")
assert comps["success"] and comps["suggested_list_price"] > 0
print(f"Comps for LST-1002: suggested ${comps['suggested_list_price']:,}")

matches = match_buyer_criteria(max_price=1200000, min_beds=3)
assert matches["success"]
print(f"Buyer matches: {matches['match_count']}")

stale = find_stale_listings(min_dom=30)
assert stale["success"]
print(f"Stale listings: {stale['count']}")

plan = create_keyword_plan("Run comps for LST-1002")
assert plan["tool_sequence"][0]["tool"] == "find_comparable_listings"
print("Planner OK:", [s["tool"] for s in plan["tool_sequence"]])

assert execute_tool("get_inventory_summary")["success"]
print("All tool tests passed")
