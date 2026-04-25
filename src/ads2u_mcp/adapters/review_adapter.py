from typing import Literal

from ads2u_mcp.adapters._coerce import as_dict, as_float, as_int, as_list_of_dicts, opt_float
from ads2u_mcp.adapters.budget_adapter import to_budget_status
from ads2u_mcp.adapters.keywords_adapter import to_keyword_row, to_search_term_row
from ads2u_mcp.schemas.keywords import SearchTermRow
from ads2u_mcp.schemas.performance import PerformanceDigest
from ads2u_mcp.schemas.review import DailyReview, ReviewSignal

_TOP_CAMPAIGNS = 5
_TOP_KEYWORDS = 10
_TOP_WASTED = 10

Severity = Literal["info", "warn", "critical"]


def to_daily_review(raw: dict[str, object]) -> DailyReview:
    """Build DailyReview from /review/{account_id} payload.

    Example:
        to_daily_review(await client.get("/review/123"))
    """
    account = as_dict(raw.get("account"))
    period = as_dict(raw.get("period"))
    perf = as_dict(raw.get("performance"))
    search_terms = as_dict(raw.get("search_terms"))
    budget = as_dict(raw.get("budget"))
    return DailyReview(
        account_id=str(account.get("account_id", "")),
        period_start=str(period.get("start", "")),
        period_end=str(period.get("end", "")),
        performance=_build_performance(perf, account),
        budget=[to_budget_status(budget)] if budget else [],
        top_campaigns=_top_campaign_names(as_list_of_dicts(raw.get("campaigns"))),
        top_keywords=[to_keyword_row(k) for k in as_list_of_dicts(raw.get("keywords_top"))][:_TOP_KEYWORDS],
        wasted_search_terms=_wasted_terms(search_terms),
        signals=[_build_signal(s) for s in as_list_of_dicts(raw.get("signals"))],
    )


def _build_performance(
    perf: dict[str, object], account: dict[str, object]
) -> list[PerformanceDigest]:
    if not perf:
        return []
    return [
        PerformanceDigest(
            platform=str(account.get("platform", "google")),
            impressions=as_int(perf.get("impressions")),
            clicks=as_int(perf.get("clicks")),
            spend=round(as_float(perf.get("spend")), 2),
            conversions=round(as_float(perf.get("conversions")), 2),
            ctr=round(as_float(perf.get("ctr")), 4),
            cpc=round(as_float(perf.get("cpc")), 2),
            cpa=opt_float(perf.get("cpa")),
            roas=opt_float(perf.get("roas")),
        )
    ]


def _top_campaign_names(campaigns: list[dict[str, object]]) -> list[str]:
    return [str(c.get("campaign_name", "")) for c in campaigns][:_TOP_CAMPAIGNS]


def _wasted_terms(search_terms: dict[str, object]) -> list[SearchTermRow]:
    rows = as_list_of_dicts(search_terms.get("top_by_spend_no_conv"))
    return [to_search_term_row(s) for s in rows][:_TOP_WASTED]


def _build_signal(raw: dict[str, object]) -> ReviewSignal:
    return ReviewSignal(
        code=str(raw.get("code", "")),
        severity=_norm_severity(str(raw.get("severity", "info"))),
        message=str(raw.get("message", "")),
    )


def _norm_severity(value: str) -> Severity:
    v = value.lower()
    if v == "info" or v == "warn" or v == "critical":
        return v
    if v in {"warning", "medium"}:
        return "warn"
    if v in {"high", "severe", "error"}:
        return "critical"
    return "info"
