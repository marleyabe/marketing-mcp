from datetime import date


def date_params(start_date: date | None, end_date: date | None) -> dict[str, str]:
    """Build query params dict with API's hyphenated start-date / end-date keys.

    Example:
        date_params(date(2026, 4, 1), None)  # {'start-date': '2026-04-01'}
    """
    params: dict[str, str] = {}
    if start_date is not None:
        params["start-date"] = start_date.isoformat()
    if end_date is not None:
        params["end-date"] = end_date.isoformat()
    return params


def keyword_params(account_id: str, start_date: date, end_date: date | None) -> dict[str, str]:
    """Build /google/keywords params (account_id is required, start_date is required)."""
    params: dict[str, str] = {"account_id": account_id, "start-date": start_date.isoformat()}
    if end_date is not None:
        params["end-date"] = end_date.isoformat()
    return params
