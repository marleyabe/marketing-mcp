from typing import Literal

from fastmcp import FastMCP

from ads2u_mcp.adapters._coerce import as_dict
from ads2u_mcp.adapters.budget_adapter import to_budget_status
from ads2u_mcp.errors import ValidationInputError
from ads2u_mcp.http.protocol import HttpTransport
from ads2u_mcp.schemas.budget import BudgetStatus


def register(mcp: FastMCP, client: HttpTransport) -> None:
    """Register the update_budget tool with the MCP app."""

    @mcp.tool
    async def update_budget(
        account_id: str,
        platform: Literal["google", "meta"],
        monthly_budget: float,
        currency: str,
        active: bool,
        confirm: bool,
    ) -> BudgetStatus:
        """MUTATES: set monthly budget for account+platform. Requires confirm=True."""
        if not confirm:
            raise ValidationInputError("confirm", confirm, "True to apply the budget change")
        if monthly_budget < 0:
            raise ValidationInputError("monthly_budget", monthly_budget, "non-negative number")
        body: dict[str, object] = {
            "platform": platform,
            "monthly_budget": monthly_budget,
            "currency": currency,
            "active": active,
        }
        raw = await client.put(f"/budget/{account_id}", body)
        return to_budget_status(as_dict(raw))
