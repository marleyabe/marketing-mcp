from fastmcp import FastMCP

from ads2u_mcp.config import Settings
from ads2u_mcp.http.client import Ads2uClient
from ads2u_mcp.http.protocol import HttpTransport
from ads2u_mcp.logging_json import configure_logging
from ads2u_mcp.tools import (
    get_account,
    get_budget,
    get_keywords,
    get_performance,
    list_accounts,
    run_daily_review,
    suggest_optimizations,
    update_budget,
)


def build_server(client: HttpTransport) -> FastMCP:
    """Construct the FastMCP server and register every tool against the given transport.

    Example:
        mcp = build_server(FakeAds2uHttp())
    """
    mcp: FastMCP = FastMCP("ads2u")
    list_accounts.register(mcp, client)
    get_account.register(mcp, client)
    get_performance.register(mcp, client)
    get_keywords.register(mcp, client)
    get_budget.register(mcp, client)
    run_daily_review.register(mcp, client)
    suggest_optimizations.register(mcp, client)
    update_budget.register(mcp, client)
    return mcp


def main() -> None:
    """CLI entry point: load settings from env, configure logging, run MCP over stdio."""
    settings = Settings()
    configure_logging(settings.log_level)
    client = Ads2uClient(
        base_url=settings.base_url,
        api_key=settings.api_key,
        timeout_s=settings.timeout_s,
    )
    mcp = build_server(client)
    mcp.run()
