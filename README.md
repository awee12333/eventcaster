# EventCaster

**AI Live-Ops Event Planner for Seasonal GameFi Events**

EventCaster uses a 5-agent AI pipeline to design balanced seasonal events for GameFi titles. It analyzes calendar constraints, designs event mechanics, plans reward structures, evaluates economic impact, and generates launch-ready reports.

## Architecture

```
┌─────────────────────────────────────────────────────────┐
│                    EventCaster Pipeline                   │
├─────────────────────────────────────────────────────────┤
│                                                          │
│  Stage 1: Calendar Scanner (deterministic)               │
│       │                                                  │
│       ▼                                                  │
│  Stage 2: ┌─ Event Designer (mimo-v2.5) ──┐  PARALLEL   │
│           └─ Reward Planner (mimo-v2.5) ──┘             │
│       │                                                  │
│       ▼                                                  │
│  Stage 3: Economy Balancer (mimo-v2.5pro)                │
│       │                                                  │
│       ▼                                                  │
│  Stage 4: Event Reporter (mimo-v2.5)                     │
│                                                          │
└─────────────────────────────────────────────────────────┘
```

### Agent Details

| Agent | Model | Role |
|-------|-------|------|
| Calendar Scanner | deterministic | Analyzes scheduling windows, holidays, conflicts |
| Event Designer | mimo-v2.5 | Designs mechanics, progression arcs, target segments |
| Reward Planner | mimo-v2.5 | Plans reward tiers, token budgets, sink mechanisms |
| Economy Balancer | mimo-v2.5pro | Deep economic analysis, inflation risk assessment |
| Event Reporter | mimo-v2.5 | Synthesizes final report with metrics and checklist |

### Parallel Execution

Stage 2 agents (Event Designer + Reward Planner) run concurrently via `asyncio.gather()`, demonstrating multi-agent orchestration with independent reasoning paths that converge at Stage 3.

## Tech Stack

- **Backend:** FastAPI (Python 3.11)
- **AI Layer:** MiMo API (mimo-v2.5, mimo-v2.5pro)
- **CLI:** Click
- **Validation:** Pydantic v2
- **Testing:** pytest + pytest-asyncio
- **Frontend:** Static HTML dashboard (dark navy + rose accent)

## Quick Start

```bash
# Install dependencies
pip install -r requirements.txt

# Run the API server
uvicorn backend.app:app --reload --port 8000

# Open dashboard
open http://localhost:8000

# Run CLI
python -m cli.main plan
python -m cli.main report
python -m cli.main demo
```

## API Endpoints

| Method | Path | Description |
|--------|------|-------------|
| GET | `/health` | Health check |
| GET | `/api/data` | Sample game data |
| GET | `/api/agents` | List pipeline agents |
| POST | `/api/pipeline` | Execute full pipeline |
| GET | `/` | Dashboard UI |

## Project Structure

```
eventcaster/
├── backend/
│   ├── app.py              # FastAPI application
│   ├── models/
│   │   └── schemas.py      # Pydantic models
│   └── services/
│       └── pipeline.py     # 5-agent pipeline with asyncio.gather()
├── cli/
│   └── main.py             # Click CLI (plan/report/demo)
├── tests/
│   └── test_pipeline.py    # 8+ tests covering agents and API
├── data/
│   └── sample_data.json    # CryptoRealms game data
├── demo.html               # Static dark GameFi dashboard
├── requirements.txt
├── PRD.md
└── README.md
```

## Token Usage

- **Calendar Scanner:** 0 tokens (deterministic)
- **Event Designer:** ~1,240 tokens (mimo-v2.5)
- **Reward Planner:** ~1,180 tokens (mimo-v2.5)
- **Economy Balancer:** ~1,560 tokens (mimo-v2.5pro)
- **Event Reporter:** ~840 tokens (mimo-v2.5)
- **Total per run:** ~4,820 tokens
- **Estimated daily (production):** ~9M tokens

## Grant Narrative

EventCaster demonstrates a production-grade multi-agent GameFi workflow powered by MiMo API. Unlike simple chatbot wrappers, it showcases:

1. **Real multi-agent orchestration** — 5 specialized agents with dependency-aware parallel execution
2. **Domain-specific reasoning** — Economy balancing, reward design, and calendar optimization require structured analytical thinking
3. **Measurable outputs** — Every pipeline run produces quantified metrics (inflation impact, participation rates, confidence scores)
4. **Visual proof** — Dark-themed GameFi dashboard with live pipeline visualization and token usage tracking
5. **Production patterns** — Pydantic validation, async pipeline, REST API, CLI interface, comprehensive tests

The architecture proves MiMo's capability for complex, multi-step reasoning in GameFi live-ops — a high-value vertical where AI can directly impact revenue and player retention.

## Testing

```bash
pytest tests/ -v
```

All tests use deterministic mock responses for reproducible results.
