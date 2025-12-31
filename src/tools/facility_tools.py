"""
Facility Management Tools

These tools provide access to building data, costs, occupancy,
and analysis functions for the agentic AI system.
"""

from typing import Dict, List, Any, Optional
import sys
sys.path.append('src')

from data.mock_data import (
    get_building_info,
    get_cost_data,
    get_historical_costs,
    get_occupancy_data,
    get_all_buildings,
    get_underutilized_buildings,
    compare_buildings as compare_buildings_data
)

def get_building_information(building_name: str) -> Dict[str, Any]:
    """
    Get comprehensive information about a specific building.
    
    Use this tool when you need basic facts about a building like:
    - Location and address
    - Size (square footage)
    - Number of floors
    - Maximum capacity
    - Amenities available
    
    Args:
        building_name (str): Name of the building (e.g., "Building A")
    
    Returns:
        Dict containing:
            - name: Building name
            - location: City location
            - address: Full street address
            - total_sqft: Total square footage
            - floors: Number of floors
            - max_capacity: Maximum occupancy (people)
            - year_built: Year of construction
            - amenities: List of available amenities
    
    Example:
        >>> get_building_information("Building A")
        {
            "name": "Building A",
            "location": "Downtown Toronto",
            "total_sqft": 50000,
            ...
        }
    """
    result = get_building_info(building_name)
    
    if "error" in result:
        return {
            "success": False,
            "error": result["error"],
            "available_buildings": get_all_buildings()
        }
    
    return {
        "success": True,
        "building": building_name,
        "data": result
    }


def get_current_costs(building_name: str, period: str = "Q4 2024") -> Dict[str, Any]:
    """
    Get current cost information for a building in a specific period.
    
    Use this tool when you need to know:
    - Total costs for a building
    - Cost per square foot
    - Breakdown by category (rent, utilities, maintenance, cleaning)
    
    Args:
        building_name (str): Name of the building
        period (str): Time period (default: "Q4 2024")
                     Options: "Q1 2024", "Q2 2024", "Q3 2024", "Q4 2024"
    
    Returns:
        Dict containing:
            - total_cost: Total quarterly cost
            - cost_per_sqft: Cost per square foot
            - breakdown: Dictionary with rent, utilities, maintenance, cleaning
            - period: Time period of the data
    
    Example:
        >>> get_current_costs("Building A", "Q4 2024")
        {
            "success": True,
            "total_cost": 150000,
            "cost_per_sqft": 3.0,
            "breakdown": {...}
        }
    """
    result = get_cost_data(building_name, period)
    
    if "error" in result:
        return {
            "success": False,
            "error": result["error"],
            "available_periods": ["Q1 2024", "Q2 2024", "Q3 2024", "Q4 2024"]
        }
    
    return {
        "success": True,
        "building": building_name,
        "period": period,
        "data": result
    }

def get_cost_trends(building_name: str) -> Dict[str, Any]:
    """
    Get historical cost data across all quarters for trend analysis.
    
    Use this tool when you need to:
    - Analyze cost trends over time
    - Identify cost increases or decreases
    - Compare quarterly changes
    
    Args:
        building_name (str): Name of the building
    
    Returns:
        Dict containing:
            - all_quarters: Dictionary of all quarterly cost data
            - trend_summary: Analysis of cost direction
    
    Example:
        >>> get_cost_trends("Building A")
        {
            "success": True,
            "quarters": {
                "Q1 2024": {...},
                "Q2 2024": {...},
                ...
            }
        }
    """
    result = get_historical_costs(building_name)
    
    if "error" in result:
        return {
            "success": False,
            "error": result["error"]
        }
    
    # Calculate trend
    quarters = ["Q1 2024", "Q2 2024", "Q3 2024", "Q4 2024"]
    costs = [result[q]["total_cost"] for q in quarters if q in result]
    
    trend = "increasing" if costs[-1] > costs[0] else "decreasing" if costs[-1] < costs[0] else "stable"
    total_change = costs[-1] - costs[0]
    percent_change = ((costs[-1] - costs[0]) / costs[0]) * 100
    
    return {
        "success": True,
        "building": building_name,
        "quarters": result,
        "trend_analysis": {
            "trend": trend,
            "total_change": total_change,
            "percent_change": round(percent_change, 2),
            "start_cost": costs[0],
            "end_cost": costs[-1]
        }
    }

def calculate_cost_change(
    building_name: str,
    period1: str = "Q3 2024",
    period2: str = "Q4 2024"
) -> Dict[str, Any]:
    """
    Calculate the cost change between two time periods.
    
    Use this tool when you need to:
    - Compare costs between two specific quarters
    - Understand what drove cost changes
    - Identify which cost categories changed most
    
    Args:
        building_name (str): Name of the building
        period1 (str): Earlier time period (default: "Q3 2024")
        period2 (str): Later time period (default: "Q4 2024")
    
    Returns:
        Dict containing:
            - absolute_change: Dollar amount change
            - percent_change: Percentage change
            - category_changes: Breakdown by cost category
    
    Example:
        >>> calculate_cost_change("Building A", "Q3 2024", "Q4 2024")
        {
            "success": True,
            "change": 20000,
            "percent_change": 15.4,
            ...
        }
    """
    cost1 = get_cost_data(building_name, period1)
    cost2 = get_cost_data(building_name, period2)
    
    if "error" in cost1 or "error" in cost2:
        return {
            "success": False,
            "error": "Could not retrieve cost data for comparison"
        }
    
    # Calculate overall change
    total_change = cost2["total_cost"] - cost1["total_cost"]
    percent_change = (total_change / cost1["total_cost"]) * 100
    
    # Calculate category changes
    category_changes = {}
    for category in cost1["breakdown"].keys():
        old_value = cost1["breakdown"][category]
        new_value = cost2["breakdown"][category]
        change = new_value - old_value
        
        category_changes[category] = {
            "old": old_value,
            "new": new_value,
            "change": change,
            "percent_change": round((change / old_value) * 100, 2) if old_value > 0 else 0
        }
    
    # Find biggest driver
    biggest_driver = max(
        category_changes.items(),
        key=lambda x: abs(x[1]["change"])
    )[0]
    
    return {
        "success": True,
        "building": building_name,
        "period1": period1,
        "period2": period2,
        "total_change": total_change,
        "percent_change": round(percent_change, 2),
        "category_changes": category_changes,
        "biggest_driver": biggest_driver,
        "biggest_driver_change": category_changes[biggest_driver]["change"]
    }

def get_occupancy_status(building_name: str) -> Dict[str, Any]:
    """
    Get current occupancy information for a building.
    
    Use this tool when you need to know:
    - Current occupancy rate
    - Number of occupied vs available desks
    - Floor-by-floor occupancy breakdown
    - Underutilized spaces
    
    Args:
        building_name (str): Name of the building
    
    Returns:
        Dict containing:
            - occupancy_rate: Current percentage occupied
            - occupied_desks: Number of desks in use
            - available_desks: Number of empty desks
            - floors_data: Floor-by-floor breakdown
            - underutilized_spaces: List of low-usage areas
    
    Example:
        >>> get_occupancy_status("Building B")
        {
            "success": True,
            "occupancy_rate": 60.0,
            "status": "Underutilized",
            ...
        }
    """
    result = get_occupancy_data(building_name)
    
    if "error" in result:
        return {
            "success": False,
            "error": result["error"]
        }
    
    # Determine status
    rate = result["occupancy_rate"]
    if rate >= 85:
        status = "Highly Utilized"
    elif rate >= 70:
        status = "Well Utilized"
    elif rate >= 50:
        status = "Underutilized"
    else:
        status = "Significantly Underutilized"
    
    return {
        "success": True,
        "building": building_name,
        "occupancy_rate": rate,
        "status": status,
        "occupied_desks": result["occupied_desks"],
        "total_desks": result["total_desks"],
        "available_desks": result["available_desks"],
        "underutilized_spaces": result.get("underutilized_spaces", []),
        "floors_data": result.get("floors_data", {})
    }

def find_underutilized_spaces(threshold: float = 70.0) -> Dict[str, Any]:
    """
    Find all buildings and spaces with occupancy below a threshold.
    """
    underutilized = get_underutilized_buildings(threshold)
    
    # Fix: Safely calculate total available desks
    total_available = 0
    for building in underutilized:
        available = building.get("available_desks", 0)
        # Ensure it's a number
        if isinstance(available, (int, float)):
            total_available += available
    
    # Generate recommendations
    recommendations = []
    for building in underutilized:
        rate = building.get("occupancy_rate", 100)
        if rate < 50:
            recommendations.append(
                f"Consider closing {building['building']} and consolidating to other facilities"
            )
        elif rate < 70:
            recommendations.append(
                f"Explore subleasing unused floors in {building['building']}"
            )
    
    return {
        "success": True,
        "threshold": threshold,
        "underutilized_buildings": underutilized,
        "total_available_desks": total_available,
        "recommendations": recommendations
    }



def compare_building_metrics(
    building1: str,
    building2: str,
    metric: str = "cost"
) -> Dict[str, Any]:
    """
    Compare two buildings on a specific metric.
    
    Use this tool when you need to:
    - Compare costs between buildings
    - Compare occupancy rates
    - Compare size and efficiency
    
    Args:
        building1 (str): First building name
        building2 (str): Second building name
        metric (str): What to compare - "cost", "occupancy", or "size"
    
    Returns:
        Dict containing comparison data and analysis
    
    Example:
        >>> compare_building_metrics("Building A", "Building B", "cost")
        {
            "success": True,
            "winner": "Building B",
            "reason": "Lower cost per square foot"
        }
    """
    result = compare_buildings_data(building1, building2, metric)
    
    # Add analysis
    analysis = {}
    
    if metric == "cost":
        cost1 = result["data"][building1].get("total_cost", 0)
        cost2 = result["data"][building2].get("total_cost", 0)
        
        winner = building1 if cost1 < cost2 else building2
        difference = abs(cost1 - cost2)
        
        analysis = {
            "winner": winner,
            "reason": f"Lower total cost by ${difference:,}",
            "cost_difference": difference
        }
    
    elif metric == "occupancy":
        rate1 = result["data"][building1].get("occupancy_rate", 0)
        rate2 = result["data"][building2].get("occupancy_rate", 0)
        
        winner = building1 if rate1 > rate2 else building2
        difference = abs(rate1 - rate2)
        
        analysis = {
            "winner": winner,
            "reason": f"Higher occupancy rate by {difference:.1f}%",
            "rate_difference": difference
        }
    
    elif metric == "size":
        sqft1 = result["data"][building1].get("total_sqft", 0)
        sqft2 = result["data"][building2].get("total_sqft", 0)
        
        analysis = {
            "larger": building1 if sqft1 > sqft2 else building2,
            "size_difference": abs(sqft1 - sqft2)
        }
    
    return {
        "success": True,
        "building1": building1,
        "building2": building2,
        "metric": metric,
        "data": result["data"],
        "analysis": analysis
    }
def analyze_portfolio() -> Dict[str, Any]:
    """
    Analyze the entire building portfolio for high-level decisions.
    
    Use this tool when you need to:
    - Evaluate overall portfolio health
    - Make decisions about expansion or consolidation
    - Get summary statistics across all buildings
    
    Returns:
        Dict containing:
            - total_buildings: Number of buildings
            - total_capacity: Total desk capacity
            - total_occupied: Total occupied desks
            - overall_occupancy_rate: Portfolio-wide occupancy
            - total_costs: Combined costs across all buildings
            - building_summary: Individual building metrics
            - recommendations: Strategic recommendations
    """
    all_buildings = get_all_buildings()
    
    total_capacity = 0
    total_occupied = 0
    total_available = 0
    total_costs = 0
    building_summaries = []
    
    # Gather data for each building
    for building_name in all_buildings:
        # Get occupancy
        occ_data = get_occupancy_data(building_name)
        capacity = occ_data.get("total_desks", 0)
        occupied = occ_data.get("occupied_desks", 0)
        available = occ_data.get("available_desks", 0)
        occ_rate = occ_data.get("occupancy_rate", 0)
        
        # Get costs
        cost_data = get_cost_data(building_name, "Q4 2024")
        building_cost = cost_data.get("total_cost", 0)
        
        # Get building info
        building_info = get_building_info(building_name)
        
        total_capacity += capacity
        total_occupied += occupied
        total_available += available
        total_costs += building_cost
        
        building_summaries.append({
            "building": building_name,
            "location": building_info.get("location", "Unknown"),
            "capacity": capacity,
            "occupied": occupied,
            "available": available,
            "occupancy_rate": occ_rate,
            "quarterly_cost": building_cost,
            "sqft": building_info.get("total_sqft", 0)
        })
    
    # Calculate overall metrics
    overall_occupancy = (total_occupied / total_capacity * 100) if total_capacity > 0 else 0
    
    # Generate strategic recommendations
    recommendations = []
    
    if overall_occupancy < 70:
        recommendations.append({
            "recommendation": "DO NOT open a new building",
            "reason": f"Portfolio is underutilized at {overall_occupancy:.1f}% occupancy",
            "action": f"Focus on filling {total_available} available desks in existing buildings"
        })
        recommendations.append({
            "recommendation": "Consider consolidation",
            "reason": "Multiple buildings have excess capacity",
            "action": "Evaluate closing least efficient building and redistributing tenants"
        })
    elif overall_occupancy < 85:
        recommendations.append({
            "recommendation": "Hold on expansion",
            "reason": f"Current occupancy at {overall_occupancy:.1f}% - room to grow",
            "action": "Monitor occupancy trends before expansion"
        })
    else:
        recommendations.append({
            "recommendation": "Consider expansion",
            "reason": f"High occupancy at {overall_occupancy:.1f}% indicates demand",
            "action": "Evaluate new building opportunities"
        })
    
    # Cost efficiency
    cost_per_desk = total_costs / total_capacity if total_capacity > 0 else 0
    recommendations.append({
        "recommendation": "Cost efficiency benchmark",
        "reason": f"Current cost per desk: ${cost_per_desk:.2f}/quarter",
        "action": "Compare against market rates"
    })
    
    return {
        "success": True,
        "portfolio_summary": {
            "total_buildings": len(all_buildings),
            "total_capacity": total_capacity,
            "total_occupied": total_occupied,
            "total_available": total_available,
            "overall_occupancy_rate": round(overall_occupancy, 2),
            "total_quarterly_costs": total_costs,
            "cost_per_desk": round(cost_per_desk, 2)
        },
        "building_summaries": building_summaries,
        "recommendations": recommendations
    }

# ============================================================================
# TOOL REGISTRY
# ============================================================================

AVAILABLE_TOOLS = {
    "get_building_information": {
        "function": get_building_information,
        "description": "Get basic information about a building (location, size, capacity, amenities)",
        "parameters": ["building_name"]
    },
    "get_current_costs": {
        "function": get_current_costs,
        "description": "Get cost data for a specific building and time period",
        "parameters": ["building_name", "period"]
    },
    "get_cost_trends": {
        "function": get_cost_trends,
        "description": "Get historical cost trends across all quarters",
        "parameters": ["building_name"]
    },
    "calculate_cost_change": {
        "function": calculate_cost_change,
        "description": "Calculate cost change between two time periods with breakdown",
        "parameters": ["building_name", "period1", "period2"]
    },
    "get_occupancy_status": {
        "function": get_occupancy_status,
        "description": "Get current occupancy data and utilization status",
        "parameters": ["building_name"]
    },
    "find_underutilized_spaces": {
        "function": find_underutilized_spaces,
        "description": "Find buildings with low occupancy and get recommendations",
        "parameters": ["threshold"]
    },
    "compare_building_metrics": {
        "function": compare_building_metrics,
        "description": "Compare two buildings on cost, occupancy, or size metrics",
        "parameters": ["building1", "building2", "metric"]
    },
    "analyze_portfolio": {                    # ← ADD THIS
        "function": analyze_portfolio,
        "description": "Analyze entire building portfolio for strategic decisions about expansion, consolidation, or optimization",
        "parameters": []
    }

}


def get_available_tools() -> List[str]:
    """Return list of all available tool names."""
    return list(AVAILABLE_TOOLS.keys())


def get_tool_description(tool_name: str) -> str:
    """Get description of a specific tool."""
    if tool_name in AVAILABLE_TOOLS:
        return AVAILABLE_TOOLS[tool_name]["description"]
    return f"Tool '{tool_name}' not found"


def execute_tool(tool_name: str, **kwargs) -> Dict[str, Any]:
    """
    Execute a tool by name with given parameters.
    
    Args:
        tool_name: Name of the tool to execute
        **kwargs: Parameters to pass to the tool
    
    Returns:
        Result from the tool execution
    """
    if tool_name not in AVAILABLE_TOOLS:
        return {
            "success": False,
            "error": f"Tool '{tool_name}' not found",
            "available_tools": get_available_tools()
        }
    
    try:
        tool_function = AVAILABLE_TOOLS[tool_name]["function"]
        result = tool_function(**kwargs)
        return result
    except Exception as e:
        return {
            "success": False,
            "error": f"Error executing tool: {str(e)}"
        }
