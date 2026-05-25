"""EventCaster FastAPI application."""
import json
from pathlib import Path

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import HTMLResponse, FileResponse

from backend.models.schemas import (
    HealthResponse,
    PipelineRequest,
    PipelineResult,
)
from backend.services.pipeline import run_pipeline, load_sample_data

app = FastAPI(
    title="EventCaster",
    description="AI live-ops event planner for seasonal GameFi events",
    version="1.0.0",
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.get("/health", response_model=HealthResponse)
async def health_check():
    """Health check endpoint."""
    return HealthResponse()


@app.get("/api/data")
async def get_sample_data():
    """Return sample game data."""
    return load_sample_data()


@app.post("/api/pipeline", response_model=PipelineResult)
async def execute_pipeline(request: PipelineRequest = PipelineRequest()):
    """Execute the full 5-agent event planning pipeline."""
    result = await run_pipeline(request.model_dump() if request else None)
    return result


@app.get("/api/agents")
async def list_agents():
    """List all agents in the pipeline."""
    return {
        "agents": [
            {
                "id": "calendar_scanner",
                "name": "Calendar Scanner",
                "model": "deterministic",
                "stage": 1,
                "description": "Analyzes scheduling windows and calendar conflicts",
            },
            {
                "id": "event_designer",
                "name": "Event Designer",
                "model": "mimo-v2.5",
                "stage": 2,
                "description": "Designs event mechanics and progression arcs",
            },
            {
                "id": "reward_planner",
                "name": "Reward Planner",
                "model": "mimo-v2.5",
                "stage": 2,
                "description": "Plans reward tiers and token budgets",
            },
            {
                "id": "economy_balancer",
                "name": "Economy Balancer",
                "model": "mimo-v2.5pro",
                "stage": 3,
                "description": "Analyzes economic impact and inflation risk",
            },
            {
                "id": "event_reporter",
                "name": "Event Reporter",
                "model": "mimo-v2.5",
                "stage": 4,
                "description": "Generates final report and launch checklist",
            },
        ],
        "parallel_stages": [2],
        "total_stages": 4,
    }


@app.get("/", response_class=HTMLResponse)
async def serve_dashboard():
    """Serve the demo dashboard."""
    demo_path = Path(__file__).parent.parent / "demo.html"
    if demo_path.exists():
        return HTMLResponse(content=demo_path.read_text())
    return HTMLResponse(content="<h1>EventCaster</h1><p>Demo dashboard not found.</p>")
