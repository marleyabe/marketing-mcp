class Ads2uError(Exception):
    """HTTP failure talking to the Ads2u API."""

    def __init__(self, status: int, path: str, body: str) -> None:
        self.status = status
        self.path = path
        self.body = body
        super().__init__(f"ads2u {status} on {path}: {body[:200]}")


class ValidationInputError(Exception):
    """Tool input failed local validation before hitting the API."""

    def __init__(self, field: str, value: object, expected: str) -> None:
        self.field = field
        self.value = value
        self.expected = expected
        super().__init__(f"invalid {field}={value!r}; expected {expected}")
