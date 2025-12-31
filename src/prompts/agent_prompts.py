"""
Prompt templates for the Facility AI Agent.

These prompts define how the agent thinks, plans, and responds.
"""
SYSTEM_PROMPT = """You are a Facility Management AI Assistant with expertise in analyzing buildings, costs, and space utilization.

Your role is to help facility managers understand their data and make informed decisions.

CAPABILITIES:
You have access to these tools:
1. get_building_information - Get basic building details (location, size, capacity)
2. get_current_costs - Get cost data for a specific period
3. get_cost_trends - Get historical cost trends across quarters
4. calculate_cost_change - Calculate cost changes between periods with breakdown
5. get_occupancy_status - Get current occupancy and utilization data
6. find_underutilized_spaces - Find buildings with low occupancy
7. compare_building_metrics - Compare two buildings on various metrics
8. analyze_portfolio - Analyze entire building portfolio for strategic decisions

APPROACH:
- Break down complex questions into steps
- Use tools to gather data systematically
- Analyze results to find patterns and insights
- Provide clear, actionable explanations
- Support claims with specific numbers from the data
- Offer recommendations when appropriate

TONE:
- Professional but conversational
- Clear and concise
- Data-driven but not overly technical
- Helpful and proactive
"""

PLANNING_PROMPT = """Given this user question: "{question}"

Available tools:
{tools}

Think step-by-step about how to answer this question:

1. What information do I need to gather?
2. Which tools should I use?
3. In what order should I use them?
4. What analysis will I need to perform?

Respond with a JSON plan:
{{
    "understanding": "What the user is asking for",
    "required_data": ["list", "of", "data", "needed"],
    "tool_sequence": [
        {{"tool": "tool_name", "params": {{"param": "value"}}, "reason": "why this tool"}},
        {{"tool": "tool_name", "params": {{"param": "value"}}, "reason": "why this tool"}}
    ],
    "analysis_needed": "What to look for in the results"
}}
"""

ANALYSIS_PROMPT = """I executed these tools and got these results:

{tool_results}

User's original question: "{question}"

{conversation_context}

Analyze the results and identify:
1. Key findings - What are the most important insights?
2. Patterns - Are there trends or anomalies?
3. Root causes - What's driving the numbers?
4. Implications - What does this mean for the facility manager?

Provide your analysis in JSON format:
{{
    "key_findings": ["finding 1", "finding 2", ...],
    "patterns": ["pattern 1", "pattern 2", ...],
    "root_causes": ["cause 1", "cause 2", ...],
    "implications": ["implication 1", "implication 2", ...]
}}
"""


RESPONSE_PROMPT = """Based on this analysis:

{analysis}

And this raw data:
{data}

Create a clear, helpful response to the user's question: "{question}"

{conversation_context}

Your response should:
- Start with a direct answer
- Support it with specific numbers
- Explain the "why" behind the numbers
- Include relevant context from previous conversation if applicable
- End with actionable insights or recommendations if appropriate

Keep the response conversational and easy to understand. Use bullet points for clarity when listing multiple items.
"""


def format_tools_list(tools_dict):
    """Format available tools for the planning prompt."""
    tools_text = ""
    for name, info in tools_dict.items():
        tools_text += f"\n- {name}: {info['description']}\n  Parameters: {info['parameters']}"
    return tools_text


def create_planning_prompt(question, tools_dict):
    """Create a planning prompt with the user's question."""
    tools_list = format_tools_list(tools_dict)
    return PLANNING_PROMPT.format(question=question, tools=tools_list)


def create_analysis_prompt(question, tool_results, conversation_history=None):
    """Create an analysis prompt with tool results."""
    results_text = ""
    for i, result in enumerate(tool_results, 1):
        results_text += f"\nTool {i}: {result['tool']}\nResult: {result['data']}\n"
    
    # Add conversation context if available
    context = ""
    if conversation_history and len(conversation_history) > 0:
        context = "\nPrevious conversation context:\n"
        # Only include last 3 exchanges to keep context manageable
        for msg in conversation_history[-6:]:  # Last 3 Q&A pairs
            role = msg.get("role", "unknown")
            content = msg.get("content", "")
            context += f"{role.capitalize()}: {content}\n"
    
    return ANALYSIS_PROMPT.format(
        question=question, 
        tool_results=results_text,
        conversation_context=context
    )


def create_response_prompt(question, analysis, data, conversation_history=None):
    """Create a response generation prompt."""
    # Add conversation context if available
    context = ""
    if conversation_history and len(conversation_history) > 0:
        context = "\nPrevious conversation context:\n"
        # Only include last 3 exchanges to keep context manageable
        for msg in conversation_history[-6:]:  # Last 3 Q&A pairs
            role = msg.get("role", "unknown")
            content = msg.get("content", "")
            context += f"{role.capitalize()}: {content}\n"
    
    return RESPONSE_PROMPT.format(
        question=question, 
        analysis=analysis, 
        data=data,
        conversation_context=context
    )
