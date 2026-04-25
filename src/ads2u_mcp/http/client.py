import logging
import time

import httpx

from ads2u_mcp.errors import Ads2uError

log = logging.getLogger(__name__)

_GET_RETRIES = 2


class Ads2uClient:
    """Thin httpx wrapper. Injects X-API-Key, translates HTTP errors to Ads2uError.

    Retries only on GET (idempotent); no retry on PUT.
    """

    def __init__(self, base_url: str, api_key: str, timeout_s: float = 20.0) -> None:
        headers = {"X-API-Key": api_key} if api_key else {}
        self._http = httpx.AsyncClient(base_url=base_url, headers=headers, timeout=timeout_s)

    async def aclose(self) -> None:
        await self._http.aclose()

    async def get(self, path: str, params: dict[str, str] | None = None) -> object:
        """GET with retry on transient failure.

        Example:
            await client.get("/clientes")
        """
        for attempt in range(_GET_RETRIES + 1):
            try:
                return await self._request("GET", path, params=params)
            except (httpx.TimeoutException, Ads2uError) as exc:
                _raise_if_terminal(exc, attempt)
        raise RuntimeError(f"unreachable: GET {path} exhausted retries without raising")

    async def put(self, path: str, json_body: dict[str, object]) -> object:
        """PUT without retry. Example: await client.put('/budget/x', {...})"""
        return await self._request("PUT", path, json_body=json_body)

    async def _request(
        self,
        method: str,
        path: str,
        params: dict[str, str] | None = None,
        json_body: dict[str, object] | None = None,
    ) -> object:
        started = time.perf_counter()
        resp = await self._http.request(method, path, params=params, json=json_body)
        elapsed_ms = int((time.perf_counter() - started) * 1000)
        log.info(
            "http",
            extra={"extra_fields": {"method": method, "path": path, "status": resp.status_code, "elapsed_ms": elapsed_ms}},
        )
        if resp.status_code >= 400:
            raise Ads2uError(status=resp.status_code, path=path, body=resp.text)
        return resp.json()


def _raise_if_terminal(exc: Exception, attempt: int) -> None:
    """Reraise the exception if it is non-retriable or the last attempt was used."""
    if isinstance(exc, Ads2uError) and exc.status < 500:
        raise exc
    if attempt == _GET_RETRIES:
        raise exc
