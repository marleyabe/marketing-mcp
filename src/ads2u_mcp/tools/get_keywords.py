from datetime import date

from fastmcp import FastMCP

from ads2u_mcp.adapters._coerce import as_list_of_dicts
from ads2u_mcp.adapters.keywords_adapter import to_keyword_rows
from ads2u_mcp.http.protocol import HttpTransport
from ads2u_mcp.schemas.keywords import KeywordRow
from ads2u_mcp.tools._params import keyword_params


def register(mcp: FastMCP, client: HttpTransport) -> None:
    """Register the get_keywords tool with the MCP app."""

    @mcp.tool
    async def get_keywords(
        account_id: str,
        start_date: date,
        end_date: date | None = None,
    ) -> list[KeywordRow]:
        """Google Ads keyword performance rows in a date range."""
        params = keyword_params(account_id, start_date, end_date)
        raw = await client.get("/google/keywords", params=params)
        return to_keyword_rows(as_list_of_dicts(raw))
