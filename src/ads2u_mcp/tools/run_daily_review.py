from datetime import date

from fastmcp import FastMCP

from ads2u_mcp.adapters._coerce import as_dict
from ads2u_mcp.adapters.review_adapter import to_daily_review
from ads2u_mcp.http.protocol import HttpTransport
from ads2u_mcp.schemas.review import DailyReview
from ads2u_mcp.tools._params import date_params


def register(mcp: FastMCP, client: HttpTransport) -> None:
    """Register the run_daily_review tool with the MCP app."""

    @mcp.tool
    async def run_daily_review(
        account_id: str,
        start_date: date | None = None,
        end_date: date | None = None,
    ) -> DailyReview:
        """Compact account review: performance, pacing, top items, signals."""
        params = date_params(start_date, end_date)
        raw = await client.get(f"/review/{account_id}", params=params or None)
        return to_daily_review(as_dict(raw))
