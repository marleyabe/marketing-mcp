from typing import Literal

from ads2u_mcp.adapters._coerce import as_float, opt_float, opt_str
from ads2u_mcp.schemas.budget import BudgetStatus

Platform = Literal["google", "meta"]


def to_budget_status(raw: dict[str, object]) -> BudgetStatus:
    """Build BudgetStatus from API payload.

    Example:
        to_budget_status({"platform": "google", "monthly_budget": 1000, "currency": "BRL"})
    """
    platform = _coerce_platform(raw.get("platform"))
    return BudgetStatus(
        platform=platform,
        monthly_budget=as_float(raw.get("monthly_budget")),
        currency=str(raw.get("currency", "BRL")),
        spent_mtd=opt_float(raw.get("spent_mtd")),
        pct_consumed=opt_float(raw.get("pct_consumed")),
        days_elapsed_pct=opt_float(raw.get("days_elapsed_pct")),
        pace_flag=opt_str(raw.get("pace_flag")),
        active=bool(raw.get("active", True)),
    )


def to_budget_list(raw_list: list[dict[str, object]]) -> list[BudgetStatus]:
    """Map a list of budget payloads through to_budget_status."""
    return [to_budget_status(item) for item in raw_list]


def _coerce_platform(value: object) -> Platform:
    if value == "google" or value == "meta":
        return value
    return "google"
