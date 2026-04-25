import json

from fastmcp import Client

from ads2u_mcp.server import build_server

_REVIEW_FIXTURE = {
    "account": {"account_id": "a1", "account_name": "ACME", "platform": "google"},
    "period": {"start": "2026-04-01", "end": "2026-04-07"},
    "performance": {"impressions": 1000, "clicks": 100, "spend": 500, "conversions": 10,
                    "ctr": 0.1, "cpc": 5, "cpa": 50, "roas": 2.5},
    "campaigns": [{"campaign_name": "brand"}, {"campaign_name": "generic"}],
    "keywords_top": [],
    "search_terms": {"top_by_spend_no_conv": []},
    "budget": {"platform": "google", "monthly_budget": 2000, "currency": "BRL"},
    "signals": [],
}


async def test_run_daily_review(fake_http):
    fake_http.register("GET", "/review/a1", _REVIEW_FIXTURE)
    mcp = build_server(fake_http)
    async with Client(mcp) as c:
        result = await c.call_tool("run_daily_review", {"account_id": "a1"})
    data = json.loads(result.content[0].text)
    assert data["account_id"] == "a1"
    assert data["top_campaigns"] == ["brand", "generic"]
    assert data["performance"][0]["spend"] == 500
