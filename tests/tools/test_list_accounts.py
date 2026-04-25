import json

from fastmcp import Client

from ads2u_mcp.server import build_server


async def test_list_accounts_returns_adapted_refs(fake_http):
    fake_http.register("GET", "/clientes", [
        {"account_id": "a1", "account_name": "ACME", "platforms": ["google"]},
        {"account_id": "a2", "account_name": "Globex", "platforms": ["google", "meta"]},
    ])
    mcp = build_server(fake_http)
    async with Client(mcp) as c:
        result = await c.call_tool("list_accounts", {})
    data = json.loads(result.content[0].text)
    assert len(data) == 2
    assert data[0]["account_id"] == "a1"
    assert data[1]["platforms"] == ["google", "meta"]
    assert fake_http.calls[0].path == "/clientes"
