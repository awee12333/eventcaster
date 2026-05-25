"""Pydantic schemas for EventCaster pipeline."""
from pydantic import BaseModel, Field
from typing import List, Optional
from datetime import date


class GameInfo(BaseModel):
    title: str
    genre: str
    daily_active_users: int
    monthly_active_users: int
    avg_session_minutes: int


class Season(BaseModel):
    name: str
    start_date: date
    end_date: date
    theme: str
    week_count: int


class Economy(BaseModel):
    currency: str
    circulating_supply: int
    daily_mint_rate: int
    daily_burn_rate: int
    inflation_rate_pct: float
    avg_wallet_balance: int
    top_10_pct_holdings: int


class PlayerSegment(BaseModel):
    name: str
    pct: int
    avg_spend_usd: float
    retention_7d: int


class PastEvent(BaseModel):
    name: str
    type: str
    duration_days: int
    participation_rate: float
    completion_rate: float
    reward_inflation_impact: float
    revenue_lift_pct: int


class Reward(BaseModel):
    id: str
    name: str
    type: str
    rarity: str
    token_cost: int


class Calendar(BaseModel):
    holidays: List[date]
    competitor_events: List[date]
    maintenance_windows: List[date]


class SampleData(BaseModel):
    game_info: GameInfo
    current_season: Season
    economy: Economy
    player_segments: List[PlayerSegment]
    past_events: List[PastEvent]
    available_rewards: List[Reward]
    calendar: Calendar


# Pipeline output schemas
class CalendarScanResult(BaseModel):
    optimal_windows: List[dict] = Field(default_factory=list)
    conflicts: List[str] = Field(default_factory=list)
    recommended_duration_days: int = 14
    agent: str = "calendar_scanner"
    model: str = "deterministic"


class EventDesign(BaseModel):
    event_name: str = ""
    event_type: str = ""
    mechanics: List[str] = Field(default_factory=list)
    progression_arc: List[dict] = Field(default_factory=list)
    target_segments: List[str] = Field(default_factory=list)
    estimated_participation: float = 0.0
    agent: str = "event_designer"
    model: str = "mimo-v2.5"


class RewardPlan(BaseModel):
    reward_tiers: List[dict] = Field(default_factory=list)
    total_token_budget: int = 0
    sink_mechanisms: List[str] = Field(default_factory=list)
    estimated_completion_rate: float = 0.0
    agent: str = "reward_planner"
    model: str = "mimo-v2.5"


class EconomyAnalysis(BaseModel):
    inflation_impact_pct: float = 0.0
    net_token_flow: int = 0
    risk_level: str = "medium"
    recommendations: List[str] = Field(default_factory=list)
    confidence: float = 0.0
    agent: str = "economy_balancer"
    model: str = "mimo-v2.5pro"


class EventReport(BaseModel):
    summary: str = ""
    key_metrics: dict = Field(default_factory=dict)
    launch_checklist: List[str] = Field(default_factory=list)
    narrative: str = ""
    agent: str = "event_reporter"
    model: str = "mimo-v2.5"


class PipelineResult(BaseModel):
    calendar_scan: CalendarScanResult
    event_design: EventDesign
    reward_plan: RewardPlan
    economy_analysis: EconomyAnalysis
    event_report: EventReport
    total_tokens_used: int = 0
    pipeline_duration_ms: int = 0


class PipelineRequest(BaseModel):
    season_theme: Optional[str] = None
    target_segments: Optional[List[str]] = None
    budget_tokens: Optional[int] = None


class HealthResponse(BaseModel):
    status: str = "ok"
    service: str = "eventcaster"
    version: str = "1.0.0"
    agents: int = 5
