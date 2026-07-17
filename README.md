# Listing Copilot — Real Estate Agent AI

> AI copilot for real estate agents: search listings, run comps/CMAs, price strategy, buyer matching, and stale-listing outreach.

**Stack:** Python · FastAPI · React · LangChain · Ollama · optional [RentCast](https://www.rentcast.io/api)

---

## Why not Century 21 / MLS directly?

Century 21 and MLS boards **do not offer a public developer API**. Live MLS data usually requires a brokerage agreement and a **RESO Web API** feed from your board or franchisor.

This project uses:

1. **Mock GTA inventory** (default) — 10 realistic listings so the product works offline
2. **Optional RentCast** — live US sale/rental listings + market data when you set `RENTCAST_API_KEY`

---

## Features

- Hybrid LLM + keyword tool planning
- 8 agent tools: search, details, comps, market, pricing strategy, buyer match, stale outreach, inventory
- React dashboard with listing cards, DOM alerts, market temperature
- Chat copilot with tool-execution visibility
- FastAPI REST API

---

## Quick Start

```bash
# Backend
python -m venv venv
source venv/bin/activate
pip install -r requirements.txt
cp .env.example .env
python -m uvicorn backend.main:app --reload --port 8000

# Frontend (other terminal)
cd frontend && npm install && npm run dev
```

Open http://localhost:5173

Requires Ollama + `ollama pull mistral` for full LLM answers (keyword tools still work with fallbacks).

### Live US data (optional)

1. Create a free RentCast API key: https://app.rentcast.io/app/api  
2. Set `RENTCAST_API_KEY` in `.env`  
3. Ask for US cities with a 2-letter state, e.g. search tools with `state=TX`

---

## Example questions

- Find 2-bed condos under $850k in Toronto
- Run comps and pricing strategy for LST-1002
- Which listings are stale and need price cuts?
- Match a buyer with $1.2M budget wanting 3+ beds
- How is the Toronto market right now?

---

## API

| Method | Path | Description |
|--------|------|-------------|
| GET | `/api/health` | Health + data source |
| GET | `/api/listings` | Active listings |
| GET | `/api/market?city=Toronto` | Market overview |
| GET | `/api/inventory` | Brokerage inventory summary |
| GET | `/api/tools` | Tool schemas |
| POST | `/api/chat` | Agent chat |

---

## Project layout

```
backend/           FastAPI
frontend/          React + Vite + Tailwind
src/
  agents/          FacilityAgent orchestrator (real-estate tools)
  planner/         Hybrid query planner
  tools/           real_estate_tools + schemas
  data/            mock listings + RentCast client
  prompts/         Agent prompts
```

---

## License

MIT
