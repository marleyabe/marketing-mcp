from dataclasses import dataclass, field

from ads2u_mcp.errors import Ads2uError


@dataclass
class Call:
    method: str
    path: str
    params: dict[str, str] | None = None
    json_body: dict[str, object] | None = None


@dataclass
class FakeAds2uHttp:
    """In-memory HttpTransport. Register responses by (method, path). Records calls."""

    responses: dict[tuple[str, str], object] = field(default_factory=dict)
    errors: dict[tuple[str, str], Ads2uError] = field(default_factory=dict)
    calls: list[Call] = field(default_factory=list)

    def register(self, method: str, path: str, response: object) -> None:
        self.responses[(method.upper(), path)] = response

    def fail(self, method: str, path: str, status: int, body: str = "") -> None:
        self.errors[(method.upper(), path)] = Ads2uError(status=status, path=path, body=body)

    async def get(self, path: str, params: dict[str, str] | None = None) -> object:
        self.calls.append(Call(method="GET", path=path, params=params))
        return self._lookup("GET", path)

    async def put(self, path: str, json_body: dict[str, object]) -> object:
        self.calls.append(Call(method="PUT", path=path, json_body=json_body))
        return self._lookup("PUT", path)

    def _lookup(self, method: str, path: str) -> object:
        err = self.errors.get((method, path))
        if err is not None:
            raise err
        if (method, path) not in self.responses:
            raise AssertionError(f"fake: no response registered for {method} {path}")
        return self.responses[(method, path)]
