import json

from fastmcp import Client

from ads2u_mcp.server import build_server


async def test_get_budget_all_platforms(fake_http):
    fake_http.register("GET", "/budget/a1", [
        {"platform": "google", "monthly_budget": 1000, "currency": "BRL", "pct_consumed": 0.5, "days_elapsed_pct": 0.4},
        {"platform": "meta", "monthly_budget": 500, "currency": "BRL"},
    ])
    mcp = build_server(fake_http)
    async with Client(mcp) as c:
        result = await c.call_tool("get_budget", {"account_id": "a1"})
    data = json.loads(result.content[0].text)
    assert len(data) == 2
    assert data[0]["platform"] == "google"
    assert data[0]["monthly_budget"] == 1000


async def test_get_budget_filtered_by_platform(fake_http):
    fake_http.register("GET", "/budget/a1/google", {
        "platform": "google", "monthly_budget": 1000, "currency": "BRL"
    })
    mcp = build_server(fake_http)
    async with Client(mcp) as c:
        result = await c.call_tool("get_budget", {"account_id": "a1", "platform": "google"})
    data = json.loads(result.content[0].text)
    assert len(data) == 1
    assert data[0]["platform"] == "google"
