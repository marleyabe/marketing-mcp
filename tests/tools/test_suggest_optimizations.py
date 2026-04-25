import json

from fastmcp import Client

from ads2u_mcp.server import build_server


def _review_with(wasted: list[dict], budget: dict | None = None):
    return {
        "account": {"account_id": "a1", "platform": "google"},
        "period": {"start": "2026-04-01", "end": "2026-04-07"},
        "performance": {"impressions": 0, "clicks": 0, "spend": 0, "conversions": 0,
                        "ctr": 0, "cpc": 0},
        "campaigns": [], "keywords_top": [],
        "search_terms": {"top_by_spend_no_conv": wasted},
        "budget": budget or {"platform": "google", "monthly_budget": 1000, "currency": "BRL"},
        "signals": [],
    }


async def test_suggest_optimizations_negatives(fake_http):
    fake_http.register("GET", "/review/a1", _review_with([
        {"search_term": "junk", "campaign_name": "c1", "spend": 200.0, "conversions": 0, "clicks": 40},
    ]))
    mcp = build_server(fake_http)
    async with Client(mcp) as c:
        result = await c.call_tool("suggest_optimizations", {"account_id": "a1", "focus": "negatives"})
    data = json.loads(result.content[0].text)
    assert any(s["kind"] == "negative_add" for s in data)


async def test_suggest_optimizations_budget_over_pace(fake_http):
    fake_http.register("GET", "/review/a1", _review_with(
        [],
        budget={"platform": "google", "monthly_budget": 1000, "currency": "BRL",
                "pct_consumed": 0.9, "days_elapsed_pct": 0.5},
    ))
    fake_http.register("GET", "/google/keywords", [])
    mcp = build_server(fake_http)
    async with Client(mcp) as c:
        result = await c.call_tool("suggest_optimizations", {"account_id": "a1"})
    data = json.loads(result.content[0].text)
    assert any(s["kind"] == "budget_adjust" for s in data)
