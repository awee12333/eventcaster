"""EventCaster CLI with Click."""
import asyncio
import json
import click

from backend.services.pipeline import run_pipeline, load_sample_data


@click.group()
def cli():
    """EventCaster - AI live-ops event planner for GameFi."""
    pass


@cli.command()
def plan():
    """Run the full event planning pipeline."""
    click.echo("🎮 EventCaster - Running 5-Agent Pipeline...")
    click.echo("=" * 50)

    result = asyncio.run(run_pipeline())

    click.echo(f"\n📅 Calendar Scanner (deterministic)")
    click.echo(f"   Duration: {result.calendar_scan.recommended_duration_days} days")
    click.echo(f"   Conflicts: {len(result.calendar_scan.conflicts)}")
    for c in result.calendar_scan.conflicts:
        click.echo(f"   ⚠️  {c}")

    click.echo(f"\n🎯 Event Designer (mimo-v2.5)")
    click.echo(f"   Event: {result.event_design.event_name}")
    click.echo(f"   Type: {result.event_design.event_type}")
    click.echo(f"   Participation: {result.event_design.estimated_participation*100:.0f}%")

    click.echo(f"\n🏆 Reward Planner (mimo-v2.5)")
    click.echo(f"   Budget: {result.reward_plan.total_token_budget:,} REALM")
    click.echo(f"   Tiers: {len(result.reward_plan.reward_tiers)}")
    click.echo(f"   Completion Rate: {result.reward_plan.estimated_completion_rate*100:.0f}%")

    click.echo(f"\n⚖️  Economy Balancer (mimo-v2.5pro)")
    click.echo(f"   Inflation Impact: {result.economy_analysis.inflation_impact_pct}%")
    click.echo(f"   Net Token Flow: {result.economy_analysis.net_token_flow:,}")
    click.echo(f"   Risk Level: {result.economy_analysis.risk_level}")
    click.echo(f"   Confidence: {result.economy_analysis.confidence*100:.0f}%")

    click.echo(f"\n📋 Event Reporter (mimo-v2.5)")
    click.echo(f"   {result.event_report.summary}")

    click.echo(f"\n{'=' * 50}")
    click.echo(f"⚡ Pipeline completed in {result.pipeline_duration_ms}ms")
    click.echo(f"🔢 Total tokens used: {result.total_tokens_used:,}")


@cli.command()
def report():
    """Generate a detailed event report."""
    click.echo("📊 EventCaster - Generating Event Report...")
    click.echo("=" * 50)

    result = asyncio.run(run_pipeline())
    report = result.event_report

    click.echo(f"\n## Summary\n{report.summary}")
    click.echo(f"\n## Key Metrics")
    for k, v in report.key_metrics.items():
        click.echo(f"   {k}: {v}")

    click.echo(f"\n## Launch Checklist")
    for item in report.launch_checklist:
        click.echo(f"   {item}")

    click.echo(f"\n## Narrative\n{report.narrative}")

    click.echo(f"\n{'=' * 50}")
    click.echo(f"⚡ Report generated in {result.pipeline_duration_ms}ms")


@cli.command()
def demo():
    """Run a quick demo showing all agents."""
    click.echo("🚀 EventCaster Demo Mode")
    click.echo("=" * 50)
    click.echo("\nLoading sample data...")

    data = load_sample_data()
    click.echo(f"   Game: {data['game_info']['title']}")
    click.echo(f"   Season: {data['current_season']['name']}")
    click.echo(f"   DAU: {data['game_info']['daily_active_users']:,}")

    click.echo("\n🤖 Launching 5-agent pipeline...")
    click.echo("   [1/4] Calendar Scanner (deterministic)... ", nl=False)
    result = asyncio.run(run_pipeline())
    click.echo("✓")
    click.echo("   [2/4] Event Designer + Reward Planner (parallel, mimo-v2.5)... ✓")
    click.echo("   [3/4] Economy Balancer (mimo-v2.5pro)... ✓")
    click.echo("   [4/4] Event Reporter (mimo-v2.5)... ✓")

    click.echo(f"\n✅ Pipeline complete!")
    click.echo(f"   Event: {result.event_design.event_name}")
    click.echo(f"   Risk: {result.economy_analysis.risk_level}")
    click.echo(f"   Confidence: {result.economy_analysis.confidence*100:.0f}%")
    click.echo(f"   Tokens: {result.total_tokens_used:,}")
    click.echo(f"   Duration: {result.pipeline_duration_ms}ms")
    click.echo(f"\n💡 Run 'python -m cli.main plan' for full details")
    click.echo(f"💡 Run 'uvicorn backend.app:app' for web dashboard")


if __name__ == "__main__":
    cli()
