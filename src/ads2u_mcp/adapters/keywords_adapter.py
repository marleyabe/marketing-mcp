from ads2u_mcp.adapters._coerce import as_float, as_int, opt_float, opt_str
from ads2u_mcp.schemas.keywords import KeywordRow, SearchTermRow


def to_keyword_row(raw: dict[str, object]) -> KeywordRow:
    """Build KeywordRow from API payload.

    Example:
        to_keyword_row({"keyword_text": "shoes", "match_type": "exact", "clicks": 10})
    """
    return KeywordRow(
        keyword=str(raw.get("keyword_text", "")),
        match_type=str(raw.get("match_type", "")),
        campaign=str(raw.get("campaign_name", "")),
        ad_group=str(raw.get("ad_group_name", "")),
        impressions=as_int(raw.get("impressions")),
        clicks=as_int(raw.get("clicks")),
        spend=round(as_float(raw.get("spend")), 2),
        conversions=round(as_float(raw.get("conversions")), 2),
        roas=opt_float(raw.get("roas")),
    )


def to_keyword_rows(raw_list: list[dict[str, object]]) -> list[KeywordRow]:
    """Map a list of keyword payloads through to_keyword_row."""
    return [to_keyword_row(item) for item in raw_list]


def to_search_term_row(raw: dict[str, object]) -> SearchTermRow:
    """Build SearchTermRow from API payload.

    Example:
        to_search_term_row({"search_term": "free shoes", "campaign_name": "C1"})
    """
    return SearchTermRow(
        term=str(raw.get("search_term", "")),
        campaign=str(raw.get("campaign_name", "")),
        matched_keyword=opt_str(raw.get("matched_keyword_text")),
        impressions=as_int(raw.get("impressions")),
        clicks=as_int(raw.get("clicks")),
        spend=round(as_float(raw.get("spend")), 2),
        conversions=round(as_float(raw.get("conversions")), 2),
        roas=opt_float(raw.get("roas")),
    )
