from fastmcp import FastMCP

from ads2u_mcp.adapters._coerce import as_list_of_dicts
from ads2u_mcp.adapters.account_adapter import to_account_refs
from ads2u_mcp.http.protocol import HttpTransport
from ads2u_mcp.schemas.account import AccountRef


def register(mcp: FastMCP, client: HttpTransport) -> None:
    """Register the list_accounts tool with the MCP app."""

    @mcp.tool
    async def list_accounts() -> list[AccountRef]:
        """List all available accounts with active platforms."""
        raw = await client.get("/clientes")
        return to_account_refs(as_list_of_dicts(raw))
