"""Real Estate AI Agent — planning, tools, and grounded response synthesis."""

import json
import os
import time
from concurrent.futures import ThreadPoolExecutor, TimeoutError as FuturesTimeoutError
from dataclasses import asdict, dataclass, field
from typing import Any, Callable, Dict, List, Optional

import requests
from dotenv import load_dotenv

from planner.query_planner import create_keyword_plan, parse_llm_plan
from prompts.agent_prompts import SYSTEM_PROMPT, create_planning_prompt, create_response_prompt
from tools.real_estate_tools import AVAILABLE_TOOLS, execute_tool
from tools.tool_schemas import format_tools_for_prompt

load_dotenv()


@dataclass
class ToolExecution:
    tool: str
    params: Dict[str, Any]
    data: Optional[Dict[str, Any]] = None
    error: Optional[str] = None
    success: bool = False
    duration_ms: int = 0


@dataclass
class AgentResponse:
    response: str
    plan: Dict[str, Any]
    tool_executions: List[ToolExecution] = field(default_factory=list)
    analysis: Dict[str, Any] = field(default_factory=dict)
    metadata: Dict[str, Any] = field(default_factory=dict)

    def to_dict(self) -> Dict[str, Any]:
        return {
            "response": self.response,
            "plan": self.plan,
            "tool_executions": [asdict(t) for t in self.tool_executions],
            "analysis": self.analysis,
            "metadata": self.metadata,
        }


class FacilityAgent:
    """Hybrid planner + tools + one LLM synthesis pass (with rich deterministic fallback)."""

    def __init__(self, verbose: bool = False):
        self.model = os.getenv("OLLAMA_MODEL", "mistral")
        self.base_url = os.getenv("OLLAMA_BASE_URL", "http://localhost:11434").rstrip("/")
        self.tools = AVAILABLE_TOOLS
        self.verbose = verbose
        # Keyword planning is default — faster and more reliable for tool selection
        self.use_llm_planning = os.getenv("USE_LLM_PLANNING", "false").lower() == "true"
        self.llm_timeout = int(os.getenv("OLLAMA_TIMEOUT", "120"))
        # Keep polish snappy so the API never feels stuck
        self.llm_response_timeout = int(os.getenv("OLLAMA_RESPONSE_TIMEOUT", "25"))
        self.use_llm_response = os.getenv("USE_LLM_RESPONSE", "true").lower() == "true"

    def _invoke_llm(self, prompt: str, timeout: Optional[int] = None) -> str:
        """Call Ollama directly so HTTP timeouts actually cancel the request."""
        response = requests.post(
            f"{self.base_url}/api/generate",
            json={
                "model": self.model,
                "prompt": prompt,
                "stream": False,
                "options": {
                    "temperature": 0.3,
                    "num_predict": 512,
                },
            },
            timeout=timeout or self.llm_timeout,
        )
        response.raise_for_status()
        text = (response.json().get("response") or "").strip()
        if not text:
            raise RuntimeError("Empty LLM response")
        return text

    def process_query(
        self,
        question: str,
        history: Optional[List[Dict]] = None,
        on_step: Optional[Callable[[str, Dict[str, Any]], None]] = None,
    ) -> AgentResponse:
        start = time.time()
        history = history or []
        llm_used = False
        llm_error: Optional[str] = None

        self._emit(on_step, "planning", {"status": "started", "question": question})
        plan = self._create_plan(question)
        self._emit(on_step, "planning", {"status": "complete", "plan": plan})

        self._emit(on_step, "executing", {"status": "started"})
        tool_executions = self._execute_plan(plan)
        self._emit(on_step, "executing", {
            "status": "complete",
            "tools": [asdict(t) for t in tool_executions],
        })

        analysis = self._build_analysis(tool_executions)

        self._emit(on_step, "responding", {"status": "started"})
        response_text = self._create_structured_response(question, tool_executions, analysis)

        if self.use_llm_response and tool_executions:
            try:
                llm_text = self._generate_llm_response(question, analysis, tool_executions, history)
                if llm_text and len(llm_text) > 40:
                    response_text = llm_text
                    llm_used = True
            except Exception as exc:
                llm_error = str(exc)
                if self.verbose:
                    print(f"  [llm] fallback after error: {exc}")

        self._emit(on_step, "responding", {"status": "complete", "llm_used": llm_used})

        elapsed_ms = int((time.time() - start) * 1000)
        return AgentResponse(
            response=response_text,
            plan=plan,
            tool_executions=tool_executions,
            analysis=analysis,
            metadata={
                "elapsed_ms": elapsed_ms,
                "tools_used": len(tool_executions),
                "planning_method": plan.get("planning_method", "unknown"),
                "llm_used": llm_used,
                "llm_error": llm_error,
            },
        )

    def _emit(
        self,
        callback: Optional[Callable[[str, Dict[str, Any]], None]],
        step: str,
        data: Dict[str, Any],
    ) -> None:
        if callback:
            callback(step, data)
        if self.verbose:
            print(f"  [{step}] {data.get('status', data)}")

    def _create_plan(self, question: str) -> Dict[str, Any]:
        if self.use_llm_planning:
            llm_plan = self._create_llm_plan(question)
            if llm_plan and llm_plan.get("tool_sequence"):
                llm_plan["planning_method"] = "llm"
                return llm_plan

        keyword_plan = create_keyword_plan(question)
        keyword_plan["planning_method"] = "keyword"
        return keyword_plan

    def _create_llm_plan(self, question: str) -> Optional[Dict[str, Any]]:
        tools_text = format_tools_for_prompt()
        planning_prompt = create_planning_prompt(question, self.tools)
        full_prompt = f"{SYSTEM_PROMPT}\n\nAvailable tools:\n{tools_text}\n\n{planning_prompt}"
        try:
            with ThreadPoolExecutor(max_workers=1) as pool:
                future = pool.submit(self._invoke_llm, full_prompt)
                plan_text = future.result(timeout=min(45, self.llm_timeout))
            return parse_llm_plan(plan_text)
        except (FuturesTimeoutError, Exception):
            return None

    def _execute_plan(self, plan: Dict[str, Any]) -> List[ToolExecution]:
        executions: List[ToolExecution] = []
        for step in plan.get("tool_sequence", []):
            tool_name = step.get("tool")
            params = step.get("params", {}) or {}
            start = time.time()
            try:
                result = execute_tool(tool_name, **params)
                executions.append(ToolExecution(
                    tool=tool_name,
                    params=params,
                    data=result,
                    success=bool(result.get("success", False)),
                    duration_ms=int((time.time() - start) * 1000),
                ))
            except Exception as exc:
                executions.append(ToolExecution(
                    tool=tool_name,
                    params=params,
                    error=str(exc),
                    success=False,
                    duration_ms=int((time.time() - start) * 1000),
                ))
        return executions

    def _build_analysis(self, tool_executions: List[ToolExecution]) -> Dict[str, Any]:
        findings: List[str] = []
        implications: List[str] = []

        for execution in tool_executions:
            if not execution.success:
                findings.append(f"{execution.tool} failed: {execution.error or 'unknown error'}")
                continue
            data = execution.data or {}

            listing = data.get("listing")
            if isinstance(listing, dict):
                findings.append(
                    f"{listing.get('id')} — {listing.get('address')}, "
                    f"{listing.get('neighborhood')}: ${listing.get('price', 0):,} "
                    f"({listing.get('beds')}bd/{listing.get('baths')}ba, "
                    f"{listing.get('sqft')} sqft, {listing.get('days_on_market')} DOM)"
                )
                if listing.get("estimated_value"):
                    delta = listing["price"] - listing["estimated_value"]
                    findings.append(
                        f"List vs estimate: ${listing['price']:,} vs "
                        f"${listing['estimated_value']:,} ({delta:+,})"
                    )

            if data.get("listings"):
                findings.append(f"Found {data.get('count', len(data['listings']))} listings")
            if data.get("matches"):
                findings.append(f"{data['match_count']} buyer matches")
            if "suggested_list_price" in data:
                findings.append(
                    f"Comp-based suggested price: ${data['suggested_list_price']:,} "
                    f"({data.get('vs_comps_pct', data.get('subject_vs_suggested_pct', 0))}% vs list)"
                )
            if data.get("pricing_assessment"):
                findings.append(data["pricing_assessment"])
                implications.append(data.get("recommended_action", ""))
            if data.get("market"):
                m = data["market"]
                findings.append(
                    f"{m.get('city')} is {m.get('market_temperature')} — "
                    f"median list ${m.get('median_list_price', 0):,}, "
                    f"avg DOM {m.get('avg_days_on_market')}"
                )
            if data.get("summary"):
                s = data["summary"]
                findings.append(
                    f"{s.get('active_sales')} active sales · "
                    f"${s.get('total_active_list_volume', 0):,} volume · "
                    f"avg DOM {s.get('avg_days_on_market')}"
                )
            if data.get("outreach_ideas"):
                implications.append(f"{len(data['outreach_ideas'])} stale listings need outreach")

        return {
            "key_findings": [f for f in findings if f],
            "patterns": [],
            "root_causes": [],
            "implications": [i for i in implications if i],
        }

    def _compact_tool_data(self, tool_executions: List[ToolExecution]) -> str:
        """Shrink tool payloads so the LLM prompt stays focused."""
        chunks = []
        for execution in tool_executions:
            if not execution.success:
                chunks.append(f"{execution.tool}: ERROR {execution.error}")
                continue
            data = execution.data or {}
            if data.get("listing"):
                chunks.append(f"{execution.tool}: {json.dumps(data['listing'], default=str)}")
            elif data.get("listings"):
                slim = [
                    {
                        "id": l.get("id"),
                        "address": l.get("address"),
                        "neighborhood": l.get("neighborhood"),
                        "price": l.get("price"),
                        "beds": l.get("beds"),
                        "baths": l.get("baths"),
                        "sqft": l.get("sqft"),
                        "dom": l.get("days_on_market"),
                        "type": l.get("property_type"),
                    }
                    for l in data["listings"][:8]
                ]
                chunks.append(f"{execution.tool}: {json.dumps(slim)}")
            elif data.get("matches"):
                slim = [
                    {
                        "id": l.get("id"),
                        "address": l.get("address"),
                        "price": l.get("price"),
                        "beds": l.get("beds"),
                        "score": l.get("match_score"),
                        "dom": l.get("days_on_market"),
                    }
                    for l in data["matches"][:8]
                ]
                chunks.append(f"{execution.tool}: {json.dumps(slim)}")
            elif data.get("comps"):
                subject = data.get("subject", {})
                comps = [
                    {
                        "id": c.get("id"),
                        "address": c.get("address"),
                        "price": c.get("price"),
                        "sqft": c.get("sqft"),
                        "pps": c.get("price_per_sqft"),
                    }
                    for c in data["comps"][:5]
                ]
                chunks.append(
                    f"{execution.tool}: subject={json.dumps({k: subject.get(k) for k in ['id','address','price','sqft','days_on_market']})} "
                    f"suggested={data.get('suggested_list_price')} vs_pct={data.get('subject_vs_suggested_pct')} "
                    f"comps={json.dumps(comps)}"
                )
            else:
                # Drop bulky keys
                slim = {k: v for k, v in data.items() if k not in ("raw", "active_listings", "pending_listings")}
                chunks.append(f"{execution.tool}: {json.dumps(slim, default=str)[:2500]}")
        return "\n".join(chunks)

    def _generate_llm_response(
        self,
        question: str,
        analysis: Dict[str, Any],
        tool_executions: List[ToolExecution],
        history: Optional[List[Dict]] = None,
    ) -> str:
        data_text = self._compact_tool_data(tool_executions)
        response_prompt = create_response_prompt(question, analysis, data_text, history)
        full_prompt = (
            f"{SYSTEM_PROMPT}\n\n{response_prompt}\n\n"
            "Write a specific answer for a real estate agent. "
            "Include the address, price, beds/baths, DOM, neighborhood, and a concrete next step. "
            "Do not say 'here's what I found' or list tool names."
        )
        return self._invoke_llm(full_prompt, timeout=self.llm_response_timeout).strip()

    def _format_money(self, value: Any) -> str:
        try:
            return f"${float(value):,.0f}"
        except (TypeError, ValueError):
            return str(value)

    def _format_listing_block(self, listing: Dict[str, Any]) -> List[str]:
        lines = [
            f"**{listing.get('id')} — {listing.get('address')}**",
            f"{listing.get('neighborhood')}, {listing.get('city')} · {listing.get('property_type')} · {listing.get('status')}",
            "",
            f"- **List price:** {self._format_money(listing.get('price'))}"
            + (f"/mo" if listing.get("listing_type") == "rent" else ""),
            f"- **Beds / baths:** {listing.get('beds')} / {listing.get('baths')}",
            f"- **Size:** {listing.get('sqft', 0):,} sqft"
            + (f" · {self._format_money(listing.get('price_per_sqft'))}/sqft" if listing.get("price_per_sqft") else ""),
            f"- **Days on market:** {listing.get('days_on_market')}",
            f"- **Listed:** {listing.get('list_date') or 'n/a'}",
        ]
        if listing.get("estimated_value"):
            delta = (listing.get("price") or 0) - listing["estimated_value"]
            lines.append(
                f"- **Value estimate:** {self._format_money(listing['estimated_value'])} "
                f"(list is {delta:+,.0f} vs estimate)"
            )
        if listing.get("rent_estimate") and listing.get("listing_type") == "sale":
            lines.append(f"- **Rent estimate:** {self._format_money(listing['rent_estimate'])}/mo")
        if listing.get("hoa"):
            lines.append(f"- **HOA:** {self._format_money(listing['hoa'])}/mo")
        if listing.get("year_built"):
            lines.append(f"- **Year built:** {listing['year_built']}")
        if listing.get("features"):
            lines.append(f"- **Features:** {', '.join(listing['features'][:6])}")
        if listing.get("description"):
            lines.extend(["", listing["description"]])
        if listing.get("agent"):
            lines.append(f"\n_Listing agent: {listing['agent']} ({listing.get('brokerage', '')})_")
        return lines

    def _create_structured_response(
        self,
        question: str,
        tool_executions: List[ToolExecution],
        analysis: Dict[str, Any],
    ) -> str:
        if not tool_executions:
            return (
                "I help with listings, comps, pricing strategy, buyer matching, and market context. "
                "Try: \"Tell me about LST-1001\", \"Comps for LST-1002\", or "
                "\"Find 2-bed condos under $850k in Toronto\"."
            )

        sections: List[str] = []

        for execution in tool_executions:
            if not execution.success:
                sections.append(f"Couldn't run **{execution.tool}**: {execution.error}")
                continue

            data = execution.data or {}

            if data.get("listing"):
                sections.append("\n".join(self._format_listing_block(data["listing"])))

            if execution.tool == "estimate_listing_strategy" and data.get("pricing_assessment"):
                sections.append(
                    f"**Pricing take:** {data['pricing_assessment']}\n"
                    f"- Current list: {self._format_money(data.get('list_price'))}\n"
                    f"- Comp-suggested: {self._format_money(data.get('suggested_list_price'))} "
                    f"({data.get('vs_comps_pct', 0):+}% vs comps)\n"
                    f"- DOM: {data.get('days_on_market')}\n"
                    f"- **Next step:** {data.get('recommended_action')}"
                )

            if data.get("comps"):
                subject = data.get("subject") or {}
                comp_lines = [
                    f"**Comps for {subject.get('id', 'listing')}** "
                    f"(suggested list {self._format_money(data.get('suggested_list_price'))}, "
                    f"{data.get('subject_vs_suggested_pct', 0):+}% vs current list):",
                ]
                for comp in data["comps"][:5]:
                    comp_lines.append(
                        f"- {comp.get('id')} · {comp.get('address')} · "
                        f"{self._format_money(comp.get('price'))} · "
                        f"{comp.get('beds')}bd/{comp.get('baths')}ba · "
                        f"{comp.get('sqft', 0):,} sqft · "
                        f"{self._format_money(comp.get('price_per_sqft'))}/sqft"
                    )
                sections.append("\n".join(comp_lines))

            if data.get("listings") and not data.get("matches"):
                lines = [f"**{data.get('count', len(data['listings']))} listings matched:**"]
                for listing in data["listings"][:8]:
                    lines.append(
                        f"- **{listing.get('id')}** · {listing.get('address')} ({listing.get('neighborhood')}) — "
                        f"{self._format_money(listing.get('price'))} · "
                        f"{listing.get('beds')}bd · {listing.get('days_on_market')} DOM · "
                        f"{listing.get('property_type')}"
                    )
                sections.append("\n".join(lines))

            if data.get("matches"):
                lines = [f"**{data.get('match_count', len(data['matches']))} buyer matches:**"]
                for listing in data["matches"][:8]:
                    lines.append(
                        f"- **{listing.get('id')}** · {listing.get('address')} — "
                        f"{self._format_money(listing.get('price'))} · "
                        f"{listing.get('beds')}bd · score {listing.get('match_score')} · "
                        f"{listing.get('days_on_market')} DOM"
                    )
                lines.append("\n**Next step:** Pick the top 2–3 and schedule showings this week.")
                sections.append("\n".join(lines))

            if data.get("market"):
                m = data["market"]
                snap = data.get("snapshot") or {}
                sections.append(
                    f"**{m.get('city')} market — {m.get('market_temperature')}**\n"
                    f"- Median list: {self._format_money(m.get('median_list_price'))}\n"
                    f"- Median sale: {self._format_money(m.get('median_sale_price'))}\n"
                    f"- Avg DOM: {m.get('avg_days_on_market')} · "
                    f"{m.get('months_of_inventory')} months inventory · "
                    f"YoY {m.get('price_change_yoy')}%\n"
                    f"- Fresh ≤10d: {snap.get('fresh_listings_10d_or_less', '—')} · "
                    f"Stale 30d+: {snap.get('stale_listings_30d_plus', '—')}\n"
                    f"- {m.get('notes', '')}"
                )

            if data.get("outreach_ideas"):
                lines = [f"**{data.get('count', 0)} stale listings (outreach):**"]
                for idea in data["outreach_ideas"][:5]:
                    lines.append(
                        f"- **{idea.get('listing_id')}** ({idea.get('days_on_market')} DOM, "
                        f"{self._format_money(idea.get('price'))}): {idea.get('talking_point')}"
                    )
                sections.append("\n".join(lines))

            if data.get("summary") and execution.tool == "get_inventory_summary":
                s = data["summary"]
                by_agent = s.get("listings_by_agent") or {}
                agent_bits = ", ".join(f"{k}: {v}" for k, v in by_agent.items())
                sections.append(
                    f"**Inventory snapshot**\n"
                    f"- Active sales: {s.get('active_sales')} · Pending: {s.get('pending')} · "
                    f"Rentals: {s.get('active_rentals')}\n"
                    f"- List volume: {self._format_money(s.get('total_active_list_volume'))}\n"
                    f"- Avg DOM: {s.get('avg_days_on_market')}\n"
                    f"- By agent: {agent_bits or 'n/a'}"
                )

        # Closing next-step if we only showed a listing detail
        tools_used = {e.tool for e in tool_executions if e.success}
        if tools_used == {"get_listing_details"}:
            listing = next(
                (e.data.get("listing") for e in tool_executions if e.data and e.data.get("listing")),
                None,
            )
            if listing:
                sections.append(
                    f"**Next step:** Ask me for comps on {listing.get('id')}, "
                    f"a pricing strategy, or buyer matches near {listing.get('neighborhood')}."
                )

        body = "\n\n".join(s for s in sections if s)
        return body or "Tools ran, but no displayable listing data came back. Try another listing ID."
