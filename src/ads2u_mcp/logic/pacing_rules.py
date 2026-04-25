from ads2u_mcp.schemas.budget import BudgetStatus

_OVER_THRESHOLD_PCT = 10.0
_UNDER_THRESHOLD_PCT = -10.0


def classify_pace(status: BudgetStatus) -> str:
    """Return on_pace | over_pace | under_pace | unknown.

    Uses (pct_consumed - days_elapsed_pct) with 10-percentage-point threshold.
    Accepts both 0-1 and 0-100 scales (auto-detected by magnitude).
    Falls back to API-provided pace_flag when metrics missing.
    """
    if status.pct_consumed is None or status.days_elapsed_pct is None:
        return status.pace_flag or "unknown"
    consumed = _to_pct(status.pct_consumed)
    elapsed = _to_pct(status.days_elapsed_pct)
    delta = consumed - elapsed
    if delta > _OVER_THRESHOLD_PCT:
        return "over_pace"
    if delta < _UNDER_THRESHOLD_PCT:
        return "under_pace"
    return "on_pace"


def _to_pct(value: float) -> float:
    return value * 100.0 if -1.0 <= value <= 1.0 else value
