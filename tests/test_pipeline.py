"""Tests for EventCaster pipeline and API."""
import asyncio
import json
import pytest
from pathlib import Path

import sys
sys.path.insert(0, str(Path(__file__).parent.parent))

from backend.models.schemas import (
    CalendarScanResult,
    EventDesign,
    RewardPlan,
    EconomyAnalysis,
    EventReport,
    PipelineResult,
    SampleData,
)
from backend.services.pipeline import (
    agent_calendar_scanner,
    agent_event_designer,
    agent_reward_planner,
    agent_economy_balancer,
    agent_event_reporter,
    run_pipeline,
    load_sample_data,
)


@pytest.fixture
def sample_data():
    return load_sample_data()


class TestSampleData:
    def test_load_sample_data(self, sample_data):
        """Test that sample data loads correctly."""
        assert "game_info" in sample_data
        assert "current_season" in sample_data
        assert "economy" in sample_data
        assert "player_segments" in sample_data
        assert "past_events" in sample_data
        assert "available_rewards" in sample_data
        assert "calendar" in sample_data

    def test_sample_data_validates(self, sample_data):
        """Test that sample data passes Pydantic validation."""
        validated = SampleData(**sample_data)
        assert validated.game_info.title == "CryptoRealms"
        assert validated.current_season.name == "Frost Siege"
        assert len(validated.player_segments) == 4


class TestCalendarScanner:
    def test_calendar_scanner_returns_result(self, sample_data):
        """Test calendar scanner produces valid output."""
        result = asyncio.run(agent_calendar_scanner(sample_data))
        assert isinstance(result, CalendarScanResult)
        assert result.agent == "calendar_scanner"
        assert result.model == "deterministic"

    def test_calendar_scanner_finds_conflicts(self, sample_data):
        """Test calendar scanner identifies conflicts."""
        result = asyncio.run(agent_calendar_scanner(sample_data))
        assert len(result.conflicts) == 3
        assert len(result.optimal_windows) == 4
        assert result.recommended_duration_days == 28


class TestEventDesigner:
    def test_event_designer_returns_design(self, sample_data):
        """Test event designer produces valid output."""
        cal = asyncio.run(agent_calendar_scanner(sample_data))
        result = asyncio.run(agent_event_designer(sample_data, cal))
        assert isinstance(result, EventDesign)
        assert result.agent == "event_designer"
        assert result.model == "mimo-v2.5"
        assert "Frost Siege" in result.event_name
        assert len(result.mechanics) > 0
        assert result.estimated_participation > 0


class TestRewardPlanner:
    def test_reward_planner_returns_plan(self, sample_data):
        """Test reward planner produces valid output."""
        cal = asyncio.run(agent_calendar_scanner(sample_data))
        result = asyncio.run(agent_reward_planner(sample_data, cal))
        assert isinstance(result, RewardPlan)
        assert result.agent == "reward_planner"
        assert result.model == "mimo-v2.5"
        assert result.total_token_budget > 0
        assert len(result.reward_tiers) == 4
        assert len(result.sink_mechanisms) > 0


class TestEconomyBalancer:
    def test_economy_balancer_returns_analysis(self, sample_data):
        """Test economy balancer produces valid output."""
        cal = asyncio.run(agent_calendar_scanner(sample_data))
        design = asyncio.run(agent_event_designer(sample_data, cal))
        plan = asyncio.run(agent_reward_planner(sample_data, cal))
        result = asyncio.run(agent_economy_balancer(sample_data, design, plan))
        assert isinstance(result, EconomyAnalysis)
        assert result.agent == "economy_balancer"
        assert result.model == "mimo-v2.5pro"
        assert result.risk_level in ["low", "medium", "high"]
        assert 0 < result.confidence <= 1.0


class TestFullPipeline:
    def test_pipeline_runs_successfully(self):
        """Test full pipeline executes and returns valid result."""
        result = asyncio.run(run_pipeline())
        assert isinstance(result, PipelineResult)
        assert result.total_tokens_used > 0
        assert result.pipeline_duration_ms > 0

    def test_pipeline_all_agents_present(self):
        """Test all 5 agents produce output."""
        result = asyncio.run(run_pipeline())
        assert result.calendar_scan.agent == "calendar_scanner"
        assert result.event_design.agent == "event_designer"
        assert result.reward_plan.agent == "reward_planner"
        assert result.economy_analysis.agent == "economy_balancer"
        assert result.event_report.agent == "event_reporter"

    def test_pipeline_report_has_content(self):
        """Test the final report has meaningful content."""
        result = asyncio.run(run_pipeline())
        assert len(result.event_report.summary) > 50
        assert len(result.event_report.key_metrics) > 0
        assert len(result.event_report.launch_checklist) > 0
        assert len(result.event_report.narrative) > 50


class TestAPI:
    """Test FastAPI endpoints."""

    @pytest.fixture
    def client(self):
        from httpx import AsyncClient, ASGITransport
        from backend.app import app
        transport = ASGITransport(app=app)
        return AsyncClient(transport=transport, base_url="http://test")

    def test_health_endpoint(self, client):
        async def _test():
            async with client as c:
                resp = await c.get("/health")
                assert resp.status_code == 200
                data = resp.json()
                assert data["status"] == "ok"
                assert data["service"] == "eventcaster"
                assert data["agents"] == 5
        asyncio.run(_test())

    def test_agents_endpoint(self, client):
        async def _test():
            async with client as c:
                resp = await c.get("/api/agents")
                assert resp.status_code == 200
                data = resp.json()
                assert len(data["agents"]) == 5
                assert data["total_stages"] == 4
        asyncio.run(_test())

    def test_pipeline_endpoint(self, client):
        async def _test():
            async with client as c:
                resp = await c.post("/api/pipeline")
                assert resp.status_code == 200
                data = resp.json()
                assert "calendar_scan" in data
                assert "event_design" in data
                assert "reward_plan" in data
                assert "economy_analysis" in data
                assert "event_report" in data
                assert data["total_tokens_used"] > 0
        asyncio.run(_test())

    def test_data_endpoint(self, client):
        async def _test():
            async with client as c:
                resp = await c.get("/api/data")
                assert resp.status_code == 200
                data = resp.json()
                assert "game_info" in data
                assert data["game_info"]["title"] == "CryptoRealms"
        asyncio.run(_test())
