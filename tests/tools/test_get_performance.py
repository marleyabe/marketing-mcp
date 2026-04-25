import json

from fastmcp import Client

from ads2u_mcp.server import build_server


async def test_get_performance_default_period(fake_http):
    fake_http.register("GET", "/google/lastweek", [
        {"impressions": 100, "clicks": 10, "spend": 50.0, "conversions": 2.0},
    ])
    fake_http.register("GET", "/meta/lastweek", [
        {"impressions": 200, "clicks": 20, "spend": 100.0, "conversions": 4.0},
    ])
    mcp = build_server(fake_http)
    async with Client(mcp) as c:
        result = await c.call_tool("get_performance", {"account_id": "a1"})
    data = json.loads(result.content[0].text)
    assert len(data) == 2
    assert data[0]["platform"] == "google"
    assert data[0]["impressions"] == 100
    assert data[1]["platform"] == "meta"


async def test_get_performance_single_platform(fake_http):
    fake_http.register("GET", "/google/yesterday", [
        {"impressions": 10, "clicks": 1, "spend": 5.0, "conversions": 0},
    ])
    mcp = build_server(fake_http)
    async with Client(mcp) as c:
        result = await c.call_tool("get_performance", {
            "account_id": "a1", "period": "yesterday", "platform": "google",
        })
    data = json.loads(result.content[0].text)
    assert len(data) == 1
    assert data[0]["platform"] == "google"


async def test_get_performance_custom_range(fake_http):
    fake_http.register("GET", "/google", [
        {"impressions": 100, "clicks": 10, "spend": 50.0, "conversions": 2.0},
    ])
    mcp = build_server(fake_http)
    async with Client(mcp) as c:
        result = await c.call_tool("get_performance", {
            "account_id": "a1", "period": "custom", "platform": "google",
            "start_date": "2026-04-01", "end_date": "2026-04-10",
        })
    data = json.loads(result.content[0].text)
    assert data[0]["impressions"] == 100
    params = fake_http.calls[-1].params or {}
    assert params.get("start-date") == "2026-04-01"
    assert params.get("end-date") == "2026-04-10"


async def test_get_performance_custom_requires_start_date(fake_http):
    mcp = build_server(fake_http)
    async with Client(mcp) as c:
        result = await c.call_tool_mcp("get_performance", {
            "account_id": "a1", "period": "custom", "platform": "google",
        })
    assert result.isError is True
