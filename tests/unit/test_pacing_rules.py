from ads2u_mcp.logic.pacing_rules import classify_pace
from ads2u_mcp.schemas.budget import BudgetStatus


def _status(pct: float | None, elapsed: float | None, flag: str | None = None) -> BudgetStatus:
    return BudgetStatus(
        platform="google",
        monthly_budget=1000.0,
        currency="BRL",
        pct_consumed=pct,
        days_elapsed_pct=elapsed,
        pace_flag=flag,
    )


def test_on_pace_when_within_10pp_fractional_scale():
    assert classify_pace(_status(0.55, 0.50)) == "on_pace"


def test_over_pace_fractional_scale():
    assert classify_pace(_status(0.80, 0.50)) == "over_pace"


def test_under_pace_fractional_scale():
    assert classify_pace(_status(0.20, 0.50)) == "under_pace"


def test_on_pace_percent_scale_like_live_api():
    # Live API returns 0-100; pct_consumed=70.89, days_elapsed_pct=80 → within 10pp
    assert classify_pace(_status(70.89, 80.0)) == "on_pace"


def test_over_pace_percent_scale():
    assert classify_pace(_status(95.0, 50.0)) == "over_pace"


def test_under_pace_percent_scale():
    assert classify_pace(_status(20.0, 50.0)) == "under_pace"


def test_falls_back_to_api_flag_when_missing_metrics():
    assert classify_pace(_status(None, 0.5, flag="over_pace")) == "over_pace"


def test_unknown_when_nothing_available():
    assert classify_pace(_status(None, None, flag=None)) == "unknown"
