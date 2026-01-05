"""
Facility AI Agent - The brain of the system.

This agent orchestrates tool usage, analyzes data, and generates insights.
"""

import json
import os
from typing import Dict, List, Any, Optional
from langchain_community.llms import Ollama
from dotenv import load_dotenv

import sys
sys.path.append('src')

from tools.facility_tools import AVAILABLE_TOOLS, execute_tool, get_available_tools
from prompts.agent_prompts import (
    SYSTEM_PROMPT,
    create_planning_prompt,
    create_analysis_prompt,
    create_response_prompt
)

# Load environment variables
load_dotenv()

# Add src to Python path
sys.path.append('src')


class FacilityAgent:
    """
    The main agent that processes queries and generates insights.
    """
    
    def __init__(self):
        """Initialize the agent with LLM and tools."""
        # Initialize Ollama
        self.llm = Ollama(
            model=os.getenv("OLLAMA_MODEL", "mistral"),
            base_url=os.getenv("OLLAMA_BASE_URL", "http://localhost:11434")
        )
        
        # Store available tools
        self.tools = AVAILABLE_TOOLS
        
        # Conversation memory
        self.conversation_history = []
        
        print("✓ Facility Agent initialized with Ollama")
    
    
    def process_query(self, question: str, history: List[Dict] = None) -> str:
        """
        Main entry point - processes a user question and returns an answer.
        
        Args:
            question (str): The user's question
            history (List[Dict]): Conversation history (optional)
        
        Returns:
            str: Natural language response
        """
        try:
            print(f"\n🤔 Processing: {question}")
            
            # Step 1: Plan the approach
            print("   └─ Planning approach...")
            plan = self._create_plan(question)
            
            # Step 2: Execute tools according to plan
            print("   └─ Executing tools...")
            tool_results = self._execute_plan(plan)
            
            # Step 3: Analyze the results
            print("   └─ Analyzing results...")
            analysis = self._analyze_results(question, tool_results, history)
            
            # Step 4: Generate final response
            print("   └─ Generating response...")
            response = self._generate_response(question, analysis, tool_results, history)
            
            return response
            
        except Exception as e:
            return f"I encountered an error while processing your question: {str(e)}\n\nPlease try rephrasing or ask a different question."

    def _create_plan(self, question: str) -> Dict[str, Any]:
        """
        Create a plan for answering the question.
        
        Uses keyword-based planning (no LLM - faster and more reliable).
        """
        print("   📋 Using keyword-based planning...")
        return self._create_fallback_plan(question)

    
    
    def _create_fallback_plan(self, question: str) -> Dict[str, Any]:
        """Create a simple fallback plan based on keywords."""
        question_lower = question.lower()
        
        plan = {
            "understanding": question,
            "required_data": [],
            "tool_sequence": [],
            "analysis_needed": "Provide relevant information"
        }
        
        print(f"      🔍 Question: '{question_lower[:60]}...'")
        
        # ========================================================================
        # PORTFOLIO-LEVEL QUESTIONS (Priority 1 - check FIRST)
        # ========================================================================
        portfolio_keywords = [
            # Expansion words
            "portfolio", "all buildings", "entire", "overall", "total",
            "new building", "5th building", "fifth building", "another building",
            "expansion", "expand", "open a", "opening",
            
            # Consolidation words
            "consolidate", "consolidation",
            
            # Strategic words
            "across buildings", "between all", "compare all"
        ]
        
        for keyword in portfolio_keywords:
            if keyword in question_lower:
                print(f"      📊 PORTFOLIO DETECTED: '{keyword}'")
                plan["tool_sequence"].append({
                    "tool": "analyze_portfolio",
                    "params": {},
                    "reason": "Portfolio-wide analysis needed"
                })
                return plan
        
        # ========================================================================
        # DIVESTMENT QUESTIONS (Priority 2)
        # ========================================================================
        divestment_keywords = [
            "sell", "close", "closing", "shut down", "divest", 
            "get rid of", "eliminate", "cut", "remove", "dispose"
        ]
        
        for keyword in divestment_keywords:
            if keyword in question_lower:
                print(f"      🏢❌ DIVESTMENT DETECTED: '{keyword}'")
                plan["tool_sequence"].append({
                    "tool": "analyze_portfolio",
                    "params": {},
                    "reason": "Analyze portfolio for divestment decision"
                })
                return plan
        
        # ========================================================================
        # UNDERUTILIZATION QUESTIONS (Priority 3)
        # ========================================================================
        if any(word in question_lower for word in ["underutilized", "underused", "low occupancy", "empty", "vacant"]):
            print("      📉 UNDERUTILIZATION DETECTED")
            plan["tool_sequence"].append({
                "tool": "find_underutilized_spaces",
                "params": {"threshold": 70.0},
                "reason": "Find underutilized spaces"
            })
            return plan
        
        # ========================================================================
        # BUILDING-SPECIFIC QUESTIONS (Priority 4)
        # ========================================================================
        
        # Extract specific building name
        building_name = None
        for bldg in ["Building A", "Building B", "Building C", "Building D"]:
            if bldg.lower() in question_lower:
                building_name = bldg
                print(f"      🏢 BUILDING DETECTED: {building_name}")
                break
        
        if building_name is None:
            building_name = "Building A"
            print(f"      🏢 NO BUILDING SPECIFIED - defaulting to {building_name}")
        
        # Cost questions
        if any(word in question_lower for word in ["cost", "expensive", "price", "spend", "budget"]):
            print("      💰 COST QUERY")
            if any(word in question_lower for word in ["increase", "change", "why", "went up", "rise", "grew"]):
                plan["tool_sequence"].append({
                    "tool": "calculate_cost_change",
                    "params": {"building_name": building_name, "period1": "Q3 2024", "period2": "Q4 2024"},
                    "reason": "Calculate cost change"
                })
            else:
                plan["tool_sequence"].append({
                    "tool": "get_current_costs",
                    "params": {"building_name": building_name, "period": "Q4 2024"},
                    "reason": "Get current costs"
                })
            return plan
        
        # Occupancy questions
        if any(word in question_lower for word in ["occupancy", "space", "utilization", "full", "capacity"]):
            print("      📊 OCCUPANCY QUERY")
            plan["tool_sequence"].append({
                "tool": "get_occupancy_status",
                "params": {"building_name": building_name},
                "reason": "Get occupancy status"
            })
            return plan
        
        # Comparison questions
        if "compare" in question_lower:
            print("      ⚖️  COMPARISON QUERY")
            plan["tool_sequence"].append({
                "tool": "compare_building_metrics",
                "params": {"building1": "Building A", "building2": "Building C", "metric": "cost"},
                "reason": "Compare buildings"
            })
            return plan
        
        # ========================================================================
        # RELEVANCE CHECK (Priority 5)
        # ========================================================================
        # Check if question has any facility-related keywords
        facility_keywords = [
            "building", "facility", "facilities", "office", "space", "desk", "desks",
            "occupancy", "cost", "rent", "lease", "sqft", "square foot", "floor",
            "utilization", "capacity", "amenities", "location", "address"
        ]
        
        has_facility_keyword = any(keyword in question_lower for keyword in facility_keywords)
        
        # Also check if building names were mentioned
        has_building_name = any(bldg.lower() in question_lower for bldg in ["Building A", "Building B", "Building C", "Building D"])
        
        if not has_facility_keyword and not has_building_name:
            print("      ⚠️  NON-FACILITY QUESTION DETECTED")
            plan["tool_sequence"] = []  # No tools to execute
            plan["analysis_needed"] = "Politely inform the user that you can only help with facility management questions about buildings, costs, occupancy, and space utilization. Suggest they ask about buildings, costs, or occupancy."
            return plan
        
        # ========================================================================
        # DEFAULT FALLBACK (Priority 6)
        # ========================================================================
        print("      ℹ️  DEFAULT: Building information")
        plan["tool_sequence"].append({
            "tool": "get_building_information",
            "params": {"building_name": building_name},
            "reason": "Get building information"
        })
        
        return plan
    

    def _execute_plan(self, plan: Dict[str, Any]) -> List[Dict[str, Any]]:
        """
        Execute the planned tool sequence.
        
        Calls each tool in order and collects results.
        """
        results = []
        
        for step in plan.get("tool_sequence", []):
            tool_name = step.get("tool")
            params = step.get("params", {})
            
            print(f"      • Calling {tool_name}...")
            
            try:
                result = execute_tool(tool_name, **params)
                results.append({
                    "tool": tool_name,
                    "params": params,
                    "data": result,
                    "success": result.get("success", False)
                })
            except Exception as e:
                print(f"      ⚠️  Error with {tool_name}: {str(e)}")
                results.append({
                    "tool": tool_name,
                    "params": params,
                    "error": str(e),
                    "success": False
                })
        
        return results

    def _analyze_results(self, question: str, tool_results: List[Dict], history: List[Dict] = None) -> Dict[str, Any]:
        """
        Analyze tool results to extract insights.
        
        Uses the LLM to understand what the data means.
        """
        # Create analysis prompt
        analysis_prompt = create_analysis_prompt(question, tool_results, history)
        
        full_prompt = f"{SYSTEM_PROMPT}\n\n{analysis_prompt}"
        
        try:
            analysis_text = self.llm.invoke(full_prompt)
            
            # Try to extract JSON
            if "```json" in analysis_text:
                analysis_text = analysis_text.split("```json")[1].split("```")[0]
            elif "```" in analysis_text:
                analysis_text = analysis_text.split("```")[1].split("```")[0]
            
            analysis = json.loads(analysis_text.strip())
            return analysis
            
        except json.JSONDecodeError:
            # Fallback: Return simple analysis
            if not tool_results:
                # No tools executed - likely non-facility question
                return {
                    "key_findings": ["Question is not related to facility management"],
                    "patterns": [],
                    "root_causes": [],
                    "implications": ["Should politely decline and redirect to facility topics"]
                }
            return {
                "key_findings": ["Data retrieved successfully"],
                "patterns": [],
                "root_causes": [],
                "implications": []
            }
    
    
    def _generate_response(
        self, 
        question: str, 
        analysis: Dict[str, Any], 
        tool_results: List[Dict],
        history: List[Dict] = None
    ) -> str:
        """
        Generate the final natural language response.
        
        Creates a clear, helpful answer based on analysis.
        """
        # Format tool results as string for the prompt
        data_text = ""
        for i, result in enumerate(tool_results, 1):
            data_text += f"\nTool {i}: {result['tool']}\nResult: {result.get('data', result)}\n"
        
        # Create response prompt
        response_prompt = create_response_prompt(question, analysis, data_text, history)
        
        full_prompt = f"{SYSTEM_PROMPT}\n\n{response_prompt}"
        
        try:
            response = self.llm.invoke(full_prompt)
            return response.strip()
            
        except Exception as e:
            # Fallback: Create basic response from tool results
            return self._create_fallback_response(tool_results)
    
    
    def _create_fallback_response(self, tool_results: List[Dict]) -> str:

        """
        Create a basic response if LLM generation fails.
        
        This is a safety net that formats tool results into readable text
        when the LLM can't generate a proper response.
        
        Args:
            tool_results: List of results from tool executions
        
        Returns:
            str: Formatted response based on tool data
        """
        response = "Here's what I found:\n\n"
        
        for result in tool_results:
            tool_name = result.get("tool", "Unknown tool")
            
            if not result.get("success"):
                # Tool failed
                error = result.get("error", "Unknown error")
                response += f"• {tool_name}: ❌ Error - {error}\n"
                continue
            
            # Tool succeeded - format the data
            response += f"• {tool_name}: ✅ Success\n"
            
            data = result.get("data", {})
            
            # Format different types of data
            if "total_cost" in data:
                response += f"  Total cost: ${data['total_cost']:,}\n"
            
            if "cost_per_sqft" in data:
                response += f"  Cost per sqft: ${data['cost_per_sqft']}\n"
            
            if "occupancy_rate" in data:
                response += f"  Occupancy rate: {data['occupancy_rate']}%\n"
            
            if "status" in data:
                response += f"  Status: {data['status']}\n"
            
            if "occupied_desks" in data and "total_desks" in data:
                response += f"  Desks: {data['occupied_desks']}/{data['total_desks']} occupied\n"
            
            if "available_desks" in data:
                response += f"  Available desks: {data['available_desks']}\n"
            
            if "total_change" in data:
                response += f"  Cost change: ${data['total_change']:,} ({data.get('percent_change', 0)}%)\n"
            
            if "biggest_driver" in data:
                response += f"  Main driver: {data['biggest_driver']}\n"
            
            # Portfolio-specific data
            if "portfolio_summary" in data:
                summary = data["portfolio_summary"]
                response += f"  Total buildings: {summary.get('total_buildings')}\n"
                response += f"  Overall occupancy: {summary.get('overall_occupancy_rate')}%\n"
                response += f"  Total available desks: {summary.get('total_available')}\n"
            
            if "recommendations" in data:
                response += f"  Recommendations:\n"
                for rec in data["recommendations"][:3]:  # Show first 3 recommendations
                    if isinstance(rec, dict):
                        response += f"    - {rec.get('recommendation', rec)}\n"
                    else:
                        response += f"    - {rec}\n"
            
            response += "\n"
        
        # Add a helpful closing
        if any(r.get("success") for r in tool_results):
            response += "💡 For more detailed analysis, try rephrasing your question.\n"
        else:
            response += "⚠️ I encountered some issues. Please try again or rephrase your question.\n"
        
        return response