"""
Mock facility data for testing the agentic AI system.
This simulates real facility management data including buildings,
costs, occupancy rates, and historical trends.
"""

from datetime import datetime, timedelta
from typing import Dict, List, Any

# Current date for relative calculations
CURRENT_DATE = datetime.now()

BUILDINGS = {
    "Building A": {
        "id": "BLDG-A",
        "name": "Building A",
        "location": "Downtown Toronto",
        "address": "123 Bay Street, Toronto, ON",
        "total_sqft": 50000,
        "floors": 10,
        "max_capacity": 400,  # people
        "year_built": 2015,
        "building_type": "Office",
        "amenities": ["Gym", "Cafeteria", "Parking", "Conference Rooms"]
    },
    "Building B": {
        "id": "BLDG-B",
        "name": "Building B",
        "location": "Midtown Toronto",
        "address": "456 Yonge Street, Toronto, ON",
        "total_sqft": 35000,
        "floors": 7,
        "max_capacity": 280,
        "year_built": 2018,
        "building_type": "Office",
        "amenities": ["Parking", "Conference Rooms"]
    },
    "Building C": {
        "id": "BLDG-C",
        "name": "Building C",
        "location": "North York",
        "address": "789 Sheppard Ave, Toronto, ON",
        "total_sqft": 65000,
        "floors": 12,
        "max_capacity": 520,
        "year_built": 2010,
        "building_type": "Office",
        "amenities": ["Gym", "Cafeteria", "Parking", "Conference Rooms", "Daycare"]
    },
    "Building D": {
        "id": "BLDG-D",
        "name": "Building D",
        "location": "Mississauga",
        "address": "321 Square One Dr, Mississauga, ON",
        "total_sqft": 28000,
        "floors": 5,
        "max_capacity": 200,
        "year_built": 2020,
        "building_type": "Office",
        "amenities": ["Parking", "Conference Rooms"]
    }
}


COST_DATA = {
    "Building A": {
        "Q1 2024": {
            "period": "Q1 2024",
            "total_cost": 120000,
            "cost_per_sqft": 2.40,
            "breakdown": {
                "rent": 75000,
                "utilities": 25000,
                "maintenance": 15000,
                "cleaning": 5000
            }
        },
        "Q2 2024": {
            "period": "Q2 2024",
            "total_cost": 125000,
            "cost_per_sqft": 2.50,
            "breakdown": {
                "rent": 75000,
                "utilities": 28000,  # Increased (summer cooling)
                "maintenance": 17000,  # Increased (repairs)
                "cleaning": 5000
            }
        },
        "Q3 2024": {
            "period": "Q3 2024",
            "total_cost": 130000,
            "cost_per_sqft": 2.60,
            "breakdown": {
                "rent": 75000,
                "utilities": 32000,  # Peak summer
                "maintenance": 18000,
                "cleaning": 5000
            }
        },
        "Q4 2024": {
            "period": "Q4 2024",
            "total_cost": 150000,
            "cost_per_sqft": 3.00,
            "breakdown": {
                "rent": 85000,  # Rent increase!
                "utilities": 38000,  # Winter heating
                "maintenance": 22000,  # Major repairs
                "cleaning": 5000
            }
        }
    },


    "Building B": {
        "Q1 2024": {
            "period": "Q1 2024",
            "total_cost": 85000,
            "cost_per_sqft": 2.43,
            "breakdown": {
                "rent": 52500,
                "utilities": 18000,
                "maintenance": 10500,
                "cleaning": 4000
            }
        },
        "Q2 2024": {
            "period": "Q2 2024",
            "total_cost": 87000,
            "cost_per_sqft": 2.49,
            "breakdown": {
                "rent": 52500,
                "utilities": 19500,
                "maintenance": 11000,
                "cleaning": 4000
            }
        },
        "Q3 2024": {
            "period": "Q3 2024",
            "total_cost": 90000,
            "cost_per_sqft": 2.57,
            "breakdown": {
                "rent": 52500,
                "utilities": 22000,
                "maintenance": 11500,
                "cleaning": 4000
            }
        },
        "Q4 2024": {
            "period": "Q4 2024",
            "total_cost": 92000,
            "cost_per_sqft": 2.63,
            "breakdown": {
                "rent": 52500,
                "utilities": 24000,
                "maintenance": 11500,
                "cleaning": 4000
            }
        }
    },
    "Building C": {
        "Q1 2024": {
            "period": "Q1 2024",
            "total_cost": 165000,
            "cost_per_sqft": 2.54,
            "breakdown": {
                "rent": 97500,
                "utilities": 38000,
                "maintenance": 22500,
                "cleaning": 7000
            }
        },
        "Q2 2024": {
            "period": "Q2 2024",
            "total_cost": 170000,
            "cost_per_sqft": 2.62,
            "breakdown": {
                "rent": 97500,
                "utilities": 41000,
                "maintenance": 24500,
                "cleaning": 7000
            }
        },
        "Q3 2024": {
            "period": "Q3 2024",
            "total_cost": 168000,
            "cost_per_sqft": 2.58,
            "breakdown": {
                "rent": 97500,
                "utilities": 39500,
                "maintenance": 24000,
                "cleaning": 7000
            }
        },
        "Q4 2024": {
            "period": "Q4 2024",
            "total_cost": 172000,
            "cost_per_sqft": 2.65,
            "breakdown": {
                "rent": 97500,
                "utilities": 43000,
                "maintenance": 24500,
                "cleaning": 7000
            }
        }
    },
    "Building D": {
        "Q1 2024": {
            "period": "Q1 2024",
            "total_cost": 68000,
            "cost_per_sqft": 2.43,
            "breakdown": {
                "rent": 42000,
                "utilities": 14000,
                "maintenance": 9000,
                "cleaning": 3000
            }
        },
        "Q2 2024": {
            "period": "Q2 2024",
            "total_cost": 70000,
            "cost_per_sqft": 2.50,
            "breakdown": {
                "rent": 42000,
                "utilities": 15500,
                "maintenance": 9500,
                "cleaning": 3000
            }
        },
        "Q3 2024": {
            "period": "Q3 2024",
            "total_cost": 71000,
            "cost_per_sqft": 2.54,
            "breakdown": {
                "rent": 42000,
                "utilities": 16500,
                "maintenance": 9500,
                "cleaning": 3000
            }
        },
        "Q4 2024": {
            "period": "Q4 2024",
            "total_cost": 73000,
            "cost_per_sqft": 2.61,
            "breakdown": {
                "rent": 42000,
                "utilities": 18000,
                "maintenance": 10000,
                "cleaning": 3000
            }
        }
    }
}


OCCUPANCY_DATA = {
    "Building A": {
        "current_occupancy": 320,  # people
        "max_capacity": 400,
        "occupancy_rate": 80.0,  # percentage
        "total_desks": 400,
        "occupied_desks": 320,
        "available_desks": 80,
        "floors_data": {
            1: {"desks": 40, "occupied": 38, "rate": 95.0},
            2: {"desks": 40, "occupied": 35, "rate": 87.5},
            3: {"desks": 40, "occupied": 32, "rate": 80.0},
            4: {"desks": 40, "occupied": 32, "rate": 80.0},
            5: {"desks": 40, "occupied": 30, "rate": 75.0},
            6: {"desks": 40, "occupied": 33, "rate": 82.5},
            7: {"desks": 40, "occupied": 32, "rate": 80.0},
            8: {"desks": 40, "occupied": 30, "rate": 75.0},
            9: {"desks": 40, "occupied": 28, "rate": 70.0},
            10: {"desks": 40, "occupied": 30, "rate": 75.0}
        },
        "underutilized_spaces": ["Floor 9", "Floor 10"],
        "peak_hours": "9 AM - 3 PM",
        "avg_daily_attendance": 85.0
    },
    "Building B": {
        "current_occupancy": 168,
        "max_capacity": 280,
        "occupancy_rate": 60.0,  # Low occupancy - opportunity!
        "total_desks": 280,
        "occupied_desks": 168,
        "available_desks": 112,
        "floors_data": {
            1: {"desks": 40, "occupied": 30, "rate": 75.0},
            2: {"desks": 40, "occupied": 28, "rate": 70.0},
            3: {"desks": 40, "occupied": 25, "rate": 62.5},
            4: {"desks": 40, "occupied": 22, "rate": 55.0},
            5: {"desks": 40, "occupied": 20, "rate": 50.0},
            6: {"desks": 40, "occupied": 23, "rate": 57.5},
            7: {"desks": 40, "occupied": 20, "rate": 50.0}
        },
        "underutilized_spaces": ["Floor 4", "Floor 5", "Floor 7"],
        "peak_hours": "10 AM - 2 PM",
        "avg_daily_attendance": 65.0
    },
    "Building C": {
        "current_occupancy": 468,
        "max_capacity": 520,
        "occupancy_rate": 90.0,  # High occupancy
        "total_desks": 520,
        "occupied_desks": 468,
        "available_desks": 52,
        "floors_data": {
            1: {"desks": 43, "occupied": 40, "rate": 93.0},
            2: {"desks": 43, "occupied": 39, "rate": 90.7},
            3: {"desks": 43, "occupied": 41, "rate": 95.3},
            4: {"desks": 43, "occupied": 40, "rate": 93.0},
            5: {"desks": 43, "occupied": 38, "rate": 88.4},
            6: {"desks": 43, "occupied": 40, "rate": 93.0},
            7: {"desks": 43, "occupied": 39, "rate": 90.7},
            8: {"desks": 43, "occupied": 38, "rate": 88.4},
            9: {"desks": 44, "occupied": 40, "rate": 90.9},
            10: {"desks": 44, "occupied": 41, "rate": 93.2},
            11: {"desks": 44, "occupied": 36, "rate": 81.8},
            12: {"desks": 44, "occupied": 36, "rate": 81.8}
        },
        "underutilized_spaces": ["Floor 11", "Floor 12"],
        "peak_hours": "8 AM - 4 PM",
        "avg_daily_attendance": 92.0
    },
    "Building D": {
        "current_occupancy": 140,
        "max_capacity": 200,
        "occupancy_rate": 70.0,
        "total_desks": 200,
        "occupied_desks": 140,
        "available_desks": 60,
        "floors_data": {
            1: {"desks": 40, "occupied": 32, "rate": 80.0},
            2: {"desks": 40, "occupied": 30, "rate": 75.0},
            3: {"desks": 40, "occupied": 28, "rate": 70.0},
            4: {"desks": 40, "occupied": 26, "rate": 65.0},
            5: {"desks": 40, "occupied": 24, "rate": 60.0}
        },
        "underutilized_spaces": ["Floor 4", "Floor 5"],
        "peak_hours": "9 AM - 3 PM",
        "avg_daily_attendance": 73.0
    }
}


def get_building_info(building_name: str) -> Dict[str, Any]:
    """
    Get basic information about a building.
    
    Args:
        building_name: Name of the building (e.g., "Building A")
    
    Returns:
        Dictionary with building information
    """
    if building_name in BUILDINGS:
        return BUILDINGS[building_name]
    else:
        return {"error": f"Building '{building_name}' not found"}


def get_cost_data(building_name: str, period: str = "Q4 2024") -> Dict[str, Any]:
    """
    Get cost data for a specific building and time period.
    
    Args:
        building_name: Name of the building
        period: Time period (e.g., "Q4 2024")
    
    Returns:
        Dictionary with cost information
    """
    if building_name in COST_DATA:
        if period in COST_DATA[building_name]:
            return COST_DATA[building_name][period]
        else:
            return {"error": f"Period '{period}' not found for {building_name}"}
    else:
        return {"error": f"Building '{building_name}' not found"}


def get_historical_costs(building_name: str) -> Dict[str, Any]:
    """
    Get all historical cost data for a building.
    
    Args:
        building_name: Name of the building
    
    Returns:
        Dictionary with all quarterly cost data
    """
    if building_name in COST_DATA:
        return COST_DATA[building_name]
    else:
        return {"error": f"Building '{building_name}' not found"}


def get_occupancy_data(building_name: str) -> Dict[str, Any]:
    """
    Get current occupancy data for a building.
    
    Args:
        building_name: Name of the building
    
    Returns:
        Dictionary with occupancy information
    """
    if building_name in OCCUPANCY_DATA:
        return OCCUPANCY_DATA[building_name]
    else:
        return {"error": f"Building '{building_name}' not found"}


def get_all_buildings() -> List[str]:
    """
    Get list of all available buildings.
    
    Returns:
        List of building names
    """
    return list(BUILDINGS.keys())


def compare_buildings(building1: str, building2: str, metric: str = "cost") -> Dict[str, Any]:
    """
    Compare two buildings on a specific metric.
    
    Args:
        building1: First building name
        building2: Second building name
        metric: What to compare ("cost", "occupancy", "size")
    
    Returns:
        Dictionary with comparison data
    """
    comparison = {
        "building1": building1,
        "building2": building2,
        "metric": metric
    }
    
    if metric == "cost":
        cost1 = get_cost_data(building1)
        cost2 = get_cost_data(building2)
        comparison["data"] = {
            building1: cost1,
            building2: cost2,
            "difference": cost1.get("total_cost", 0) - cost2.get("total_cost", 0)
        }
    
    elif metric == "occupancy":
        occ1 = get_occupancy_data(building1)
        occ2 = get_occupancy_data(building2)
        comparison["data"] = {
            building1: occ1,
            building2: occ2,
            "rate_difference": occ1.get("occupancy_rate", 0) - occ2.get("occupancy_rate", 0)
        }
    
    elif metric == "size":
        info1 = get_building_info(building1)
        info2 = get_building_info(building2)
        comparison["data"] = {
            building1: info1,
            building2: info2,
            "sqft_difference": info1.get("total_sqft", 0) - info2.get("total_sqft", 0)
        }
    
    return comparison


def get_underutilized_buildings(threshold: float = 70.0) -> List[Dict[str, Any]]:
    """
    Find buildings with occupancy below a certain threshold.
    
    Args:
        threshold: Occupancy rate threshold (default 70%)
    
    Returns:
        List of underutilized buildings with details
    """
    underutilized = []
    
    for building_name in BUILDINGS.keys():
        occ_data = get_occupancy_data(building_name)
        if occ_data.get("occupancy_rate", 100) < threshold:
            underutilized.append({
                "building": building_name,
                "occupancy_rate": occ_data.get("occupancy_rate"),
                "available_desks": occ_data.get("available_desks"),
                "underutilized_spaces": occ_data.get("underutilized_spaces", [])
            })
    
    return underutilized
