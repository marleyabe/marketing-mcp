from datetime import date
from typing import Literal

from fastmcp import FastMCP

from ads2u_mcp.adapters._coerce import as_list_of_dicts
from ads2u_mcp.adapters.performance_adapter import aggregate_daily_rows
from ads2u_mcp.errors import ValidationInputError
from ads2u_mcp.http.protocol import HttpTransport
from ads2u_mcp.schemas.performance import PerformanceDigest

Period = Literal["yesterday", "lastweek", "lastmonth", "custom"]
Platform = Literal["google", "meta", "both"]


def register(mcp: FastMCP, client: HttpTransport) -> None:
    """Register the get_performance tool with the MCP app."""

    @mcp.tool
    async def get_performance(
        account_id: str,
        period: Period = "lastweek",
        platform: Platform = "both",
        start_date: date | None = None,
        end_date: date | None = None,
    ) -> list[PerformanceDigest]:
        """Aggregated performance metrics per platform for a period."""
        _validate(period, start_date)
        platforms = ["google", "meta"] if platform == "both" else [platform]
        return [await _fetch(client, account_id, period, p, start_date, end_date) for p in platforms]


def _validate(period: str, start_date: date | None) -> None:
    if period == "custom" and start_date is None:
        raise ValidationInputError("start_date", None, "required when period='custom'")


async def _fetch(
    client: HttpTransport,
    account_id: str,
    period: str,
    platform: str,
    start_date: date | None,
    end_date: date | None,
) -> PerformanceDigest:
    raw = await _fetch_raw(client, account_id, period, platform, start_date, end_date)
    return aggregate_daily_rows(as_list_of_dicts(raw), platform=platform)


async def _fetch_raw(
    client: HttpTransport,
    account_id: str,
    period: str,
    platform: str,
    start_date: date | None,
    end_date: date | None,
) -> object:
    if period != "custom":
        return await client.get(f"/{platform}/{period}", params={"account_id": account_id})
    assert start_date is not None, "start_date enforced by _validate when period='custom'"
    params = {"account_id": account_id, "start-date": start_date.isoformat()}
    if end_date is not None:
        params["end-date"] = end_date.isoformat()
    return await client.get(f"/{platform}", params=params)
