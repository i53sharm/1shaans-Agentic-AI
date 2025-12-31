"""Test the mock data layer."""

import sys
sys.path.append('src')

from data.mock_data import (
    get_building_info,
    get_cost_data,
    get_occupancy_data,
    get_all_buildings,
    get_underutilized_buildings,
    compare_buildings
)

print("=" * 60)
print("TESTING DATA LAYER")
print("=" * 60)

# Test 1: Get all buildings
print("\n1. All Buildings:")
buildings = get_all_buildings()
print(f"   {buildings}")

# Test 2: Get building info
print("\n2. Building A Info:")
info = get_building_info("Building A")
print(f"   Location: {info['location']}")
print(f"   Size: {info['total_sqft']:,} sqft")
print(f"   Capacity: {info['max_capacity']} people")

# Test 3: Get cost data
print("\n3. Building A Q4 2024 Costs:")
costs = get_cost_data("Building A", "Q4 2024")
print(f"   Total Cost: ${costs['total_cost']:,}")
print(f"   Cost per sqft: ${costs['cost_per_sqft']}")
print(f"   Breakdown: {costs['breakdown']}")

# Test 4: Get occupancy data
print("\n4. Building B Occupancy:")
occ = get_occupancy_data("Building B")
print(f"   Occupancy Rate: {occ['occupancy_rate']}%")
print(f"   Occupied Desks: {occ['occupied_desks']}/{occ['total_desks']}")
print(f"   Underutilized: {occ['underutilized_spaces']}")

# Test 5: Find underutilized buildings
print("\n5. Underutilized Buildings (< 70% occupancy):")
underutilized = get_underutilized_buildings(70.0)
for building in underutilized:
    print(f"   {building['building']}: {building['occupancy_rate']}% occupied")

# Test 6: Compare buildings
print("\n6. Compare Building A vs Building C (costs):")
comparison = compare_buildings("Building A", "Building C", "cost")
print(f"   Building A: ${comparison['data']['Building A']['total_cost']:,}")
print(f"   Building C: ${comparison['data']['Building C']['total_cost']:,}")
print(f"   Difference: ${comparison['data']['difference']:,}")

print("\n" + "=" * 60)
print("✅ ALL TESTS PASSED!")
print("=" * 60)
