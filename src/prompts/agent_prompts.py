"""Prompt templates for the Real Estate AI Agent."""

SYSTEM_PROMPT = """You are a Real Estate AI Assistant for licensed agents and brokerages.

You help with active listings, comps/CMAs, pricing strategy, buyer matching, stale-listing
outreach, and local market context. Always ground answers in tool data — cite listing IDs,
prices, days on market, and neighborhoods. Be concise, professional, and actionable.

Available tools:
1. search_listings — filter active sale/rental inventory
2. get_listing_details — full detail for a listing ID (e.g. LST-1001)
3. find_comparable_listings — comps + suggested list price
4. get_market_overview — city market temperature and inventory
5. estimate_listing_strategy — pricing/marketing recommendation
6. match_buyer_criteria — match homes to buyer budget/beds/type
7. find_stale_listings — long-DOM outreach opportunities
8. get_inventory_summary — brokerage pipeline summary

Never invent listing IDs or prices. If tools return empty results, say so and suggest filters.
"""

PLANNING_PROMPT = """Given this user question: "{question}"

Available tools:
{tools}

Respond with a JSON plan only:
{{
    "understanding": "What the agent/user needs",
    "required_data": ["data needed"],
    "tool_sequence": [
        {{"tool": "tool_name", "params": {{"param": "value"}}, "reason": "why"}}
    ],
    "analysis_needed": "What to look for"
}}
"""

ANALYSIS_PROMPT = """Tool results:

{tool_results}

User question: "{question}"

{conversation_context}

Analyze in JSON:
{{
    "key_findings": ["..."],
    "patterns": ["..."],
    "root_causes": ["..."],
    "implications": ["..."]
}}
"""

RESPONSE_PROMPT = """Based on this analysis:

{analysis}

And this data:
{data}

Answer the real estate professional's question: "{question}"

{conversation_context}

Rules:
- Lead with a direct answer
- Cite listing IDs, prices, DOM, and neighborhoods
- Give a clear next action (call seller, schedule showing, adjust price, etc.)
- Use short bullets when listing multiple properties
"""


def format_tools_list(tools_dict):
    tools_text = ""
    for name, info in tools_dict.items():
        tools_text += f"\n- {name}: {info['description']}\n  Parameters: {info['parameters']}"
    return tools_text


def create_planning_prompt(question, tools_dict):
    tools_list = format_tools_list(tools_dict)
    return PLANNING_PROMPT.format(question=question, tools=tools_list)


def create_analysis_prompt(question, tool_results, conversation_history=None):
    results_text = ""
    for i, result in enumerate(tool_results, 1):
        results_text += f"\nTool {i}: {result['tool']}\nResult: {result['data']}\n"

    context = ""
    if conversation_history:
        context = "\nPrevious conversation:\n"
        for msg in conversation_history[-6:]:
            context += f"{msg.get('role', 'unknown').capitalize()}: {msg.get('content', '')}\n"

    return ANALYSIS_PROMPT.format(
        question=question,
        tool_results=results_text,
        conversation_context=context,
    )


def create_response_prompt(question, analysis, data, conversation_history=None):
    context = ""
    if conversation_history:
        context = "\nPrevious conversation:\n"
        for msg in conversation_history[-6:]:
            context += f"{msg.get('role', 'unknown').capitalize()}: {msg.get('content', '')}\n"

    return RESPONSE_PROMPT.format(
        question=question,
        analysis=analysis,
        data=data,
        conversation_context=context,
    )
