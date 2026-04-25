import json

from fastmcp import Client

from ads2u_mcp.server import build_server


async def test_update_budget_refuses_without_confirm(fake_http):
    mcp = build_server(fake_http)
    async with Client(mcp) as c:
        result = await c.call_tool_mcp("update_budget", {
            "account_id": "a1", "platform": "google", "monthly_budget": 2000,
            "currency": "BRL", "active": True, "confirm": False,
        })
    assert result.isError is True
    puts = [c for c in fake_http.calls if c.method == "PUT"]
    assert puts == [], "PUT must not be called without confirm=True"


async def test_update_budget_applies_with_confirm(fake_http):
    fake_http.register("PUT", "/budget/a1", {
        "platform": "google", "monthly_budget": 2500, "currency": "BRL", "active": True,
    })
    mcp = build_server(fake_http)
    async with Client(mcp) as c:
        result = await c.call_tool("update_budget", {
            "account_id": "a1", "platform": "google", "monthly_budget": 2500,
            "currency": "BRL", "active": True, "confirm": True,
        })
    data = json.loads(result.content[0].text)
    assert data["monthly_budget"] == 2500
    puts = [c for c in fake_http.calls if c.method == "PUT"]
    assert len(puts) == 1
    assert puts[0].json_body == {
        "platform": "google", "monthly_budget": 2500, "currency": "BRL", "active": True,
    }


async def test_update_budget_rejects_negative(fake_http):
    mcp = build_server(fake_http)
    async with Client(mcp) as c:
        result = await c.call_tool_mcp("update_budget", {
            "account_id": "a1", "platform": "google", "monthly_budget": -1,
            "currency": "BRL", "active": True, "confirm": True,
        })
    assert result.isError is True
    assert [c for c in fake_http.calls if c.method == "PUT"] == []
