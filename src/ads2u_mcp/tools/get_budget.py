from typing import Literal

from fastmcp import FastMCP

from ads2u_mcp.adapters._coerce import as_dict, as_list_of_dicts
from ads2u_mcp.adapters.budget_adapter import to_budget_list, to_budget_status
from ads2u_mcp.http.protocol import HttpTransport
from ads2u_mcp.schemas.budget import BudgetStatus


def register(mcp: FastMCP, client: HttpTransport) -> None:
    """Register the get_budget tool with the MCP app."""

    @mcp.tool
    async def get_budget(
        account_id: str,
        platform: Literal["google", "meta"] | None = None,
    ) -> list[BudgetStatus]:
        """Monthly budget and pacing for an account (optionally filtered by platform)."""
        if platform is None:
            raw = await client.get(f"/budget/{account_id}")
            return to_budget_list(as_list_of_dicts(raw))
        raw = await client.get(f"/budget/{account_id}/{platform}")
        single = as_dict(raw)
        return [to_budget_status(single)] if single else []
