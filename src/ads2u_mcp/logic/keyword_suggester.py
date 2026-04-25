from ads2u_mcp.schemas.keywords import KeywordRow, SearchTermRow
from ads2u_mcp.schemas.review import OptimizationSuggestion

_HIGH_ROAS = 2.0
_MIN_CLICKS = 20
_WASTE_SPEND = 50.0


def suggest_new_keywords(terms: list[SearchTermRow]) -> list[OptimizationSuggestion]:
    """Propose adding search terms with high ROAS as new keywords."""
    picks = [t for t in terms if (t.roas or 0) >= _HIGH_ROAS and t.clicks >= _MIN_CLICKS]
    picks.sort(key=lambda t: t.roas or 0, reverse=True)
    return [_to_keyword_add(t) for t in picks[:5]]


def suggest_negatives(terms: list[SearchTermRow]) -> list[OptimizationSuggestion]:
    """Propose adding negatives for search terms with high spend and zero conversions."""
    picks = [t for t in terms if t.conversions == 0 and t.spend >= _WASTE_SPEND]
    picks.sort(key=lambda t: t.spend, reverse=True)
    return [_to_negative_add(t) for t in picks[:5]]


def suggest_pauses(keywords: list[KeywordRow]) -> list[OptimizationSuggestion]:
    """Propose pausing keywords with high spend and zero conversions."""
    picks = [k for k in keywords if k.conversions == 0 and k.spend >= _WASTE_SPEND]
    picks.sort(key=lambda k: k.spend, reverse=True)
    return [_to_bid_adjust(k) for k in picks[:5]]


def _to_keyword_add(term: SearchTermRow) -> OptimizationSuggestion:
    return OptimizationSuggestion(
        kind="keyword_add",
        rationale=f"Search term '{term.term}' converts well (ROAS {term.roas}).",
        evidence=f"clicks={term.clicks}, conversions={term.conversions}, roas={term.roas}",
        suggested_action=f"Add '{term.term}' as keyword in campaign '{term.campaign}'.",
        confidence="high" if (term.roas or 0) >= 3.0 else "medium",
    )


def _to_negative_add(term: SearchTermRow) -> OptimizationSuggestion:
    return OptimizationSuggestion(
        kind="negative_add",
        rationale=f"Search term '{term.term}' spends without converting.",
        evidence=f"spend={term.spend}, conversions=0",
        suggested_action=f"Add '{term.term}' as negative keyword in campaign '{term.campaign}'.",
        confidence="high",
    )


def _to_bid_adjust(keyword: KeywordRow) -> OptimizationSuggestion:
    return OptimizationSuggestion(
        kind="bid_adjust",
        rationale=f"Keyword '{keyword.keyword}' spends without converting.",
        evidence=f"spend={keyword.spend}, conversions=0, clicks={keyword.clicks}",
        suggested_action=f"Lower bid or pause keyword '{keyword.keyword}' in '{keyword.campaign}'.",
        confidence="medium",
    )
