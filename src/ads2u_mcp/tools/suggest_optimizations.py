from datetime import date, timedelta
from typing import Literal

from fastmcp import FastMCP

from ads2u_mcp.adapters._coerce import as_dict, as_list_of_dicts
from ads2u_mcp.adapters.keywords_adapter import to_keyword_rows
from ads2u_mcp.adapters.review_adapter import to_daily_review
from ads2u_mcp.http.protocol import HttpTransport
from ads2u_mcp.logic.bid_advisor import suggest_budget_adjustments
from ads2u_mcp.logic.keyword_suggester import (
    suggest_negatives,
    suggest_new_keywords,
    suggest_pauses,
)
from ads2u_mcp.schemas.keywords import KeywordRow
from ads2u_mcp.schemas.review import DailyReview, OptimizationSuggestion
from ads2u_mcp.tools._params import date_params, keyword_params

Focus = Literal["keywords", "bids", "negatives", "all"]
_BID_LOOKBACK_DAYS = 30


def register(mcp: FastMCP, client: HttpTransport) -> None:
    """Register the suggest_optimizations tool with the MCP app."""

    @mcp.tool
    async def suggest_optimizations(
        account_id: str,
        start_date: date | None = None,
        end_date: date | None = None,
        focus: Focus = "all",
    ) -> list[OptimizationSuggestion]:
        """Suggest keyword/bid/negative/budget changes based on recent review data."""
        review = await _fetch_review(client, account_id, start_date, end_date)
        out: list[OptimizationSuggestion] = []
        if focus in {"keywords", "all"}:
            out.extend(suggest_new_keywords(review.wasted_search_terms))
        if focus in {"negatives", "all"}:
            out.extend(suggest_negatives(review.wasted_search_terms))
        if focus in {"bids", "all"}:
            keywords = await _fetch_keywords(client, account_id, start_date, end_date)
            out.extend(suggest_pauses(keywords))
        if focus == "all":
            out.extend(suggest_budget_adjustments(review.budget))
        return out


async def _fetch_review(
    client: HttpTransport,
    account_id: str,
    start_date: date | None,
    end_date: date | None,
) -> DailyReview:
    params = date_params(start_date, end_date)
    raw = await client.get(f"/review/{account_id}", params=params or None)
    return to_daily_review(as_dict(raw))


async def _fetch_keywords(
    client: HttpTransport,
    account_id: str,
    start_date: date | None,
    end_date: date | None,
) -> list[KeywordRow]:
    effective_start = start_date or (date.today() - timedelta(days=_BID_LOOKBACK_DAYS))
    params = keyword_params(account_id, effective_start, end_date)
    raw = await client.get("/google/keywords", params=params)
    return to_keyword_rows(as_list_of_dicts(raw))
