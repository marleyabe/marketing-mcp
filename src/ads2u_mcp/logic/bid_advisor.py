from ads2u_mcp.schemas.budget import BudgetStatus
from ads2u_mcp.schemas.review import OptimizationSuggestion

from ads2u_mcp.logic.pacing_rules import classify_pace


def suggest_budget_adjustments(budgets: list[BudgetStatus]) -> list[OptimizationSuggestion]:
    """Budget-level suggestions based on pacing classification."""
    out: list[OptimizationSuggestion] = []
    for b in budgets:
        pace = classify_pace(b)
        if pace == "over_pace":
            out.append(_over_pace(b))
        elif pace == "under_pace":
            out.append(_under_pace(b))
    return out


def _over_pace(b: BudgetStatus) -> OptimizationSuggestion:
    return OptimizationSuggestion(
        kind="budget_adjust",
        rationale=f"{b.platform} budget pacing ahead of month elapsed.",
        evidence=f"pct_consumed={b.pct_consumed}, days_elapsed_pct={b.days_elapsed_pct}",
        suggested_action="Reduce daily budgets or tighten bids to avoid early cap-out.",
        confidence="high",
    )


def _under_pace(b: BudgetStatus) -> OptimizationSuggestion:
    return OptimizationSuggestion(
        kind="budget_adjust",
        rationale=f"{b.platform} budget pacing behind schedule.",
        evidence=f"pct_consumed={b.pct_consumed}, days_elapsed_pct={b.days_elapsed_pct}",
        suggested_action="Raise bids, broaden targeting, or increase daily budgets to meet monthly goal.",
        confidence="medium",
    )
