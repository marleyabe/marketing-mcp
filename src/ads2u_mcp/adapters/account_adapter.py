from ads2u_mcp.schemas.account import AccountRef


def to_account_ref(raw: dict[str, object]) -> AccountRef:
    """Build AccountRef from API payload.

    Example:
        to_account_ref({"account_id": "123", "account_name": "ACME", "platforms": ["google"]})
    """
    platforms_raw = raw.get("platforms") or []
    platforms = [str(p) for p in platforms_raw] if isinstance(platforms_raw, list) else []
    return AccountRef(
        account_id=str(raw.get("account_id", "")),
        account_name=str(raw.get("account_name", "")),
        platforms=platforms,
    )


def to_account_refs(raw_list: list[dict[str, object]]) -> list[AccountRef]:
    """Map a list of account payloads through to_account_ref."""
    return [to_account_ref(item) for item in raw_list]
