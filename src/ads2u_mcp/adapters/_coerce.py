from ads2u_mcp.errors import ValidationInputError


def opt_float(value: object) -> float | None:
    """Coerce optional numeric payload field to float; passthrough None."""
    if value is None:
        return None
    if isinstance(value, (int, float, str)):
        return float(value)
    raise ValidationInputError("opt_float", value, "int | float | str | None")


def opt_str(value: object) -> str | None:
    """Coerce optional payload field to str; passthrough None."""
    if value is None:
        return None
    return str(value)


def as_int(value: object) -> int:
    """Coerce numeric payload field to int; treat None as 0."""
    if value is None:
        return 0
    if isinstance(value, (int, float, str)):
        return int(value)
    raise ValidationInputError("as_int", value, "int | float | str | None")


def as_float(value: object) -> float:
    """Coerce numeric payload field to float; treat None as 0.0."""
    if value is None:
        return 0.0
    if isinstance(value, (int, float, str)):
        return float(value)
    raise ValidationInputError("as_float", value, "int | float | str | None")


def as_dict(value: object) -> dict[str, object]:
    """Return value if it is a dict, else empty dict (for forgiving payload parsing)."""
    return value if isinstance(value, dict) else {}


def as_list_of_dicts(value: object) -> list[dict[str, object]]:
    """Return list filtered to dict items only; non-list returns []."""
    if not isinstance(value, list):
        return []
    return [item for item in value if isinstance(item, dict)]
