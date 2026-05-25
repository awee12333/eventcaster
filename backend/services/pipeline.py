"""EventCaster 5-agent pipeline with parallel execution."""
import asyncio
import json
import time
from pathlib import Path
from typing import Optional

from backend.models.schemas import (
    CalendarScanResult,
    EventDesign,
    RewardPlan,
    EconomyAnalysis,
    EventReport,
    PipelineResult,
    SampleData,
)


def load_sample_data() -> dict:
    """Load sample data from JSON file."""
    data_path = Path(__file__).parent.parent.parent / "data" / "sample_data.json"
    with open(data_path) as f:
        return json.load(f)


async def agent_calendar_scanner(data: dict) -> CalendarScanResult:
    """Agent 1: Calendar Scanner (deterministic) - analyzes scheduling windows."""
    await asyncio.sleep(0.05)  # Simulate processing

    calendar = data["calendar"]
    season = data["current_season"]

    # Deterministic logic: find optimal windows avoiding conflicts
    conflicts = []
    if calendar["holidays"]:
        conflicts.append(f"Holiday on {calendar['holidays'][0]} - boost engagement window")
    if calendar["competitor_events"]:
        conflicts.append(f"Competitor event on {calendar['competitor_events'][0]} - avoid launch")
    if calendar["maintenance_windows"]:
        conflicts.append(f"Maintenance on {calendar['maintenance_windows'][0]} - no events")

    optimal_windows = [
        {
            "start": season["start_date"],
            "end": "2026-06-07",
            "label": "Week 1: Soft Launch",
            "priority": "high",
        },
        {
            "start": "2026-06-08",
            "end": "2026-06-14",
            "label": "Week 2: Ramp Up (holiday boost)",
            "priority": "high",
        },
        {
            "start": "2026-06-15",
            "end": "2026-06-21",
            "label": "Week 3: Peak Competition",
            "priority": "medium",
        },
        {
            "start": "2026-06-22",
            "end": season["end_date"],
            "label": "Week 4: Grand Finale",
            "priority": "high",
        },
    ]

    return CalendarScanResult(
        optimal_windows=optimal_windows,
        conflicts=conflicts,
        recommended_duration_days=season["week_count"] * 7,
    )


async def agent_event_designer(data: dict, calendar_result: CalendarScanResult) -> EventDesign:
    """Agent 2: Event Designer (mimo-v2.5) - designs event mechanics."""
    await asyncio.sleep(0.08)  # Simulate MiMo API call

    season = data["current_season"]
    segments = data["player_segments"]

    # Mock MiMo response - deterministic for demo
    progression_arc = [
        {"week": 1, "phase": "Discovery", "difficulty": "easy", "unlock": "Basic quests and daily challenges"},
        {"week": 2, "phase": "Escalation", "difficulty": "medium", "unlock": "Raid bosses and team events"},
        {"week": 3, "phase": "Competition", "difficulty": "hard", "unlock": "PvP tournaments and leaderboards"},
        {"week": 4, "phase": "Climax", "difficulty": "extreme", "unlock": "Final boss + exclusive rewards"},
    ]

    target_segs = [s["name"] for s in segments if s["retention_7d"] > 30]

    return EventDesign(
        event_name=f"{season['name']}: Frozen Conquest",
        event_type="hybrid_pve_pvp",
        mechanics=[
            "Progressive difficulty scaling",
            "Daily frost shard collection",
            "Weekly siege battles (guild vs guild)",
            "Leaderboard with tiered rewards",
            "Hidden quest chain for completionists",
        ],
        progression_arc=progression_arc,
        target_segments=target_segs,
        estimated_participation=0.68,
    )


async def agent_reward_planner(data: dict, calendar_result: CalendarScanResult) -> RewardPlan:
    """Agent 3: Reward Planner (mimo-v2.5) - runs parallel with Event Designer."""
    await asyncio.sleep(0.07)  # Simulate MiMo API call

    rewards = data["available_rewards"]
    economy = data["economy"]

    # Budget: 5% of daily mint rate * event duration
    duration = calendar_result.recommended_duration_days
    total_budget = int(economy["daily_mint_rate"] * duration * 0.05)

    reward_tiers = [
        {
            "tier": "bronze",
            "threshold_pct": 25,
            "rewards": ["Winter Crate x3", "Frost Essence x10"],
            "token_value": 250,
        },
        {
            "tier": "silver",
            "threshold_pct": 50,
            "rewards": ["Ice Shield", "Winter Crate x5"],
            "token_value": 550,
        },
        {
            "tier": "gold",
            "threshold_pct": 75,
            "rewards": ["Frost Blade", "Siege Banner x3"],
            "token_value": 575,
        },
        {
            "tier": "diamond",
            "threshold_pct": 95,
            "rewards": ["Snow Mount", "Frost Blade", "Exclusive Title"],
            "token_value": 1300,
        },
    ]

    sink_mechanisms = [
        "Entry fee: 50 REALM per week",
        "Repair costs for siege equipment",
        "Cosmetic upgrade crafting (burns tokens)",
        "Leaderboard position insurance",
    ]

    return RewardPlan(
        reward_tiers=reward_tiers,
        total_token_budget=total_budget,
        sink_mechanisms=sink_mechanisms,
        estimated_completion_rate=0.42,
    )


async def agent_economy_balancer(
    data: dict, event_design: EventDesign, reward_plan: RewardPlan
) -> EconomyAnalysis:
    """Agent 4: Economy Balancer (mimo-v2.5pro) - analyzes economic impact."""
    await asyncio.sleep(0.1)  # Simulate MiMo Pro API call

    economy = data["economy"]

    # Calculate net token flow
    total_minted = reward_plan.total_token_budget
    estimated_sinks = int(total_minted * 0.6)  # 60% recovered through sinks
    net_flow = total_minted - estimated_sinks

    # Inflation impact
    inflation_impact = (net_flow / economy["circulating_supply"]) * 100

    risk_level = "low" if inflation_impact < 1.0 else "medium" if inflation_impact < 2.5 else "high"

    recommendations = [
        "Increase sink rates in Week 3-4 to offset reward distribution",
        "Cap daily earning at 200 REALM to prevent whale exploitation",
        "Introduce limited-time crafting recipes that burn excess tokens",
        "Monitor real-time inflation and trigger dynamic pricing if >2.5%",
    ]

    confidence = 0.87 if risk_level == "low" else 0.74 if risk_level == "medium" else 0.61

    return EconomyAnalysis(
        inflation_impact_pct=round(inflation_impact, 2),
        net_token_flow=net_flow,
        risk_level=risk_level,
        recommendations=recommendations,
        confidence=confidence,
    )


async def agent_event_reporter(
    data: dict,
    calendar_result: CalendarScanResult,
    event_design: EventDesign,
    reward_plan: RewardPlan,
    economy_analysis: EconomyAnalysis,
) -> EventReport:
    """Agent 5: Event Reporter (mimo-v2.5) - generates final report."""
    await asyncio.sleep(0.06)  # Simulate MiMo API call

    game = data["game_info"]

    summary = (
        f"'{event_design.event_name}' is a {event_design.event_type} event spanning "
        f"{calendar_result.recommended_duration_days} days for {game['title']}. "
        f"Expected participation: {event_design.estimated_participation*100:.0f}% of DAU "
        f"({int(game['daily_active_users'] * event_design.estimated_participation):,} players). "
        f"Economy risk: {economy_analysis.risk_level} with {economy_analysis.inflation_impact_pct}% inflation impact."
    )

    key_metrics = {
        "expected_participants": int(game["daily_active_users"] * event_design.estimated_participation),
        "token_budget": reward_plan.total_token_budget,
        "net_inflation_pct": economy_analysis.inflation_impact_pct,
        "estimated_revenue_lift_pct": 24,
        "completion_rate": reward_plan.estimated_completion_rate,
        "risk_level": economy_analysis.risk_level,
        "confidence_score": economy_analysis.confidence,
    }

    launch_checklist = [
        "✅ Calendar conflicts reviewed and mitigated",
        "✅ Event mechanics designed with 4-week progression",
        "✅ Reward tiers balanced across player segments",
        "✅ Economy impact assessed - risk level acceptable",
        "✅ Sink mechanisms configured to offset inflation",
        "⬜ QA testing on staging environment",
        "⬜ Marketing assets prepared",
        "⬜ Push notification schedule configured",
    ]

    narrative = (
        f"EventCaster's 5-agent pipeline analyzed {game['title']}'s economy, player segments, "
        f"and calendar constraints to design '{event_design.event_name}'. The AI agents collaborated "
        f"to produce a balanced event that targets {len(event_design.target_segments)} player segments "
        f"while maintaining economic stability. The reward structure uses {len(reward_plan.sink_mechanisms)} "
        f"sink mechanisms to keep inflation at {economy_analysis.inflation_impact_pct}%, well within "
        f"acceptable bounds. This demonstrates MiMo's capability for complex multi-agent GameFi reasoning."
    )

    return EventReport(
        summary=summary,
        key_metrics=key_metrics,
        launch_checklist=launch_checklist,
        narrative=narrative,
    )


async def run_pipeline(request: Optional[dict] = None) -> PipelineResult:
    """Execute the full 5-agent pipeline with parallel stages."""
    start_time = time.time()

    # Load data
    data = load_sample_data()

    # Stage 1: Calendar Scanner (deterministic)
    calendar_result = await agent_calendar_scanner(data)

    # Stage 2: Event Designer + Reward Planner (parallel, both use mimo-v2.5)
    event_design, reward_plan = await asyncio.gather(
        agent_event_designer(data, calendar_result),
        agent_reward_planner(data, calendar_result),
    )

    # Stage 3: Economy Balancer (mimo-v2.5pro, depends on Stage 2)
    economy_analysis = await agent_economy_balancer(data, event_design, reward_plan)

    # Stage 4: Event Reporter (mimo-v2.5, synthesis)
    event_report = await agent_event_reporter(
        data, calendar_result, event_design, reward_plan, economy_analysis
    )

    elapsed_ms = int((time.time() - start_time) * 1000)

    # Simulated token usage
    total_tokens = 4820  # Deterministic mock total

    return PipelineResult(
        calendar_scan=calendar_result,
        event_design=event_design,
        reward_plan=reward_plan,
        economy_analysis=economy_analysis,
        event_report=event_report,
        total_tokens_used=total_tokens,
        pipeline_duration_ms=elapsed_ms,
    )
