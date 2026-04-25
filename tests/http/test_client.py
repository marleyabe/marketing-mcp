import httpx
import pytest
import respx

from ads2u_mcp.errors import Ads2uError
from ads2u_mcp.http.client import Ads2uClient


@pytest.fixture
async def client():
    c = Ads2uClient(base_url="https://api.test", api_key="secret", timeout_s=5.0)
    yield c
    await c.aclose()


async def test_get_sends_api_key_header_and_returns_json(client):
    with respx.mock(base_url="https://api.test") as mock:
        route = mock.get("/clientes").mock(return_value=httpx.Response(200, json=[{"a": 1}]))
        data = await client.get("/clientes")
        assert data == [{"a": 1}]
        assert route.calls.last.request.headers["X-API-Key"] == "secret"


async def test_get_with_params(client):
    with respx.mock(base_url="https://api.test") as mock:
        mock.get("/google", params={"start-date": "2026-04-01"}).mock(
            return_value=httpx.Response(200, json=[])
        )
        result = await client.get("/google", params={"start-date": "2026-04-01"})
        assert result == []


async def test_get_retries_on_5xx(client):
    with respx.mock(base_url="https://api.test") as mock:
        route = mock.get("/flaky").mock(
            side_effect=[
                httpx.Response(503, text="busy"),
                httpx.Response(200, json={"ok": True}),
            ]
        )
        result = await client.get("/flaky")
        assert result == {"ok": True}
        assert route.call_count == 2


async def test_get_raises_on_4xx_without_retry(client):
    with respx.mock(base_url="https://api.test") as mock:
        route = mock.get("/nope").mock(return_value=httpx.Response(404, text="not found"))
        with pytest.raises(Ads2uError) as exc:
            await client.get("/nope")
        assert exc.value.status == 404
        assert exc.value.path == "/nope"
        assert route.call_count == 1


async def test_put_does_not_retry_on_5xx(client):
    with respx.mock(base_url="https://api.test") as mock:
        route = mock.put("/budget/x").mock(return_value=httpx.Response(500, text="boom"))
        with pytest.raises(Ads2uError):
            await client.put("/budget/x", {"monthly_budget": 100})
        assert route.call_count == 1


async def test_put_returns_json_on_success(client):
    with respx.mock(base_url="https://api.test") as mock:
        mock.put("/budget/x").mock(return_value=httpx.Response(200, json={"id": "x"}))
        result = await client.put("/budget/x", {"monthly_budget": 100})
        assert result == {"id": "x"}
