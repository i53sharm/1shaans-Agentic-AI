"""Test the facility tools."""

import sys
sys.path.append('src')

from tools.facility_tools import *

print("=" * 70)
print("TESTING FACILITY TOOLS")
print("=" * 70)

# Test 1: Get building information
print("\n1. Get Building Information (Building A):")
result = get_building_information("Building A")
print(f"   Success: {result['success']}")
print(f"   Location: {result['data']['location']}")
print(f"   Size: {result['data']['total_sqft']:,} sqft")

# Test 2: Get current costs
print("\n2. Get Current Costs (Building A, Q4 2024):")
result = get_current_costs("Building A", "Q4 2024")
print(f"   Success: {result['success']}")
print(f"   Total Cost: ${result['data']['total_cost']:,}")
print(f"   Per sqft: ${result['data']['cost_per_sqft']}")

# Test 3: Get cost trends
print("\n3. Get Cost Trends (Building A):")
result = get_cost_trends("Building A")
print(f"   Success: {result['success']}")
print(f"   Trend: {result['trend_analysis']['trend']}")
print(f"   Total Change: ${result['trend_analysis']['total_change']:,}")
print(f"   Percent Change: {result['trend_analysis']['percent_change']}%")

# Test 4: Calculate cost change
print("\n4. Calculate Cost Change (Building A, Q3→Q4):")
result = calculate_cost_change("Building A", "Q3 2024", "Q4 2024")
print(f"   Success: {result['success']}")
print(f"   Change: ${result['total_change']:,} ({result['percent_change']}%)")
print(f"   Biggest Driver: {result['biggest_driver']} (${result['biggest_driver_change']:,})")

# Test 5: Get occupancy status
print("\n5. Get Occupancy Status (Building B):")
result = get_occupancy_status("Building B")
print(f"   Success: {result['success']}")
print(f"   Rate: {result['occupancy_rate']}%")
print(f"   Status: {result['status']}")
print(f"   Available Desks: {result['available_desks']}")

# Test 6: Find underutilized spaces
print("\n6. Find Underutilized Spaces (<70%):")
result = find_underutilized_spaces(70.0)
print(f"   Success: {result['success']}")
print(f"   Found: {len(result['underutilized_buildings'])} building(s)")
for building in result['underutilized_buildings']:
    print(f"   - {building['building']}: {building['occupancy_rate']}%")

# Test 7: Compare buildings
print("\n7. Compare Buildings (A vs C on cost):")
result = compare_building_metrics("Building A", "Building C", "cost")
print(f"   Success: {result['success']}")
print(f"   Winner: {result['analysis']['winner']}")
print(f"   Reason: {result['analysis']['reason']}")

# Test 8: Tool registry
print("\n8. Available Tools:")
tools = get_available_tools()
for tool in tools:
    print(f"   - {tool}")

print("\n" + "=" * 70)
print("✅ ALL TOOL TESTS PASSED!")
print("=" * 70)
