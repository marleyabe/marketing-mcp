from ads2u_mcp.adapters._coerce import as_float, as_int
from ads2u_mcp.schemas.performance import PerformanceDigest


def aggregate_daily_rows(rows: list[dict[str, object]], platform: str) -> PerformanceDigest:
    """Sum daily metric rows into a single digest for the given platform.

    Example:
        aggregate_daily_rows([{"impressions": 100, "clicks": 5, "spend": 10}], "google")
    """
    impressions, clicks, spend, conversions = _sum_rows(rows)
    ctr, cpc, cpa = _compute_ratios(impressions, clicks, spend, conversions)
    return PerformanceDigest(
        platform=platform,
        impressions=impressions,
        clicks=clicks,
        spend=round(spend, 2),
        conversions=round(conversions, 2),
        ctr=round(ctr, 4),
        cpc=round(cpc, 2),
        cpa=round(cpa, 2) if cpa is not None else None,
        roas=None,
    )


def _sum_rows(rows: list[dict[str, object]]) -> tuple[int, int, float, float]:
    impressions = 0
    clicks = 0
    spend = 0.0
    conversions = 0.0
    for row in rows:
        impressions += as_int(row.get("impressions"))
        clicks += as_int(row.get("clicks"))
        spend += as_float(row.get("spend"))
        conversions += as_float(row.get("conversions"))
    return impressions, clicks, spend, conversions


def _compute_ratios(
    impressions: int, clicks: int, spend: float, conversions: float
) -> tuple[float, float, float | None]:
    ctr = clicks / impressions if impressions else 0.0
    cpc = spend / clicks if clicks else 0.0
    cpa = spend / conversions if conversions else None
    return ctr, cpc, cpa
