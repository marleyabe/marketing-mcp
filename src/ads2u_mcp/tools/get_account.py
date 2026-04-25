from fastmcp import FastMCP

from ads2u_mcp.adapters._coerce import as_dict
from ads2u_mcp.adapters.account_adapter import to_account_ref
from ads2u_mcp.http.protocol import HttpTransport
from ads2u_mcp.schemas.account import AccountRef


def register(mcp: FastMCP, client: HttpTransport) -> None:
    """Register the get_account tool with the MCP app."""

    @mcp.tool
    async def get_account(account_id: str) -> AccountRef:
        """Get details of a single account."""
        raw = await client.get(f"/clientes/{account_id}")
        return to_account_ref(as_dict(raw))
