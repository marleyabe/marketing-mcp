from ads2u_mcp.logic.keyword_suggester import (
    suggest_negatives,
    suggest_new_keywords,
    suggest_pauses,
)
from ads2u_mcp.schemas.keywords import KeywordRow, SearchTermRow


def _term(name: str, spend: float, conv: float, roas: float | None, clicks: int = 50) -> SearchTermRow:
    return SearchTermRow(
        term=name, campaign="c1", matched_keyword=None,
        impressions=100, clicks=clicks, spend=spend, conversions=conv, roas=roas,
    )


def test_new_keywords_picks_high_roas():
    terms = [_term("buy shoes", 30, 5, roas=4.0), _term("free stuff", 100, 0, roas=0.0)]
    out = suggest_new_keywords(terms)
    assert len(out) == 1
    assert out[0].kind == "keyword_add"
    assert "buy shoes" in out[0].suggested_action


def test_new_keywords_skips_low_click_volume():
    terms = [_term("noise", 10, 1, roas=5.0, clicks=3)]
    assert suggest_new_keywords(terms) == []


def test_negatives_picks_wasteful_terms():
    terms = [_term("junk term", 200, 0, roas=0.0)]
    out = suggest_negatives(terms)
    assert len(out) == 1
    assert out[0].kind == "negative_add"


def test_pauses_picks_wasteful_keywords():
    kws = [KeywordRow(keyword="bad", match_type="broad", campaign="c1", ad_group="g1",
                     impressions=100, clicks=30, spend=80.0, conversions=0, roas=0.0)]
    out = suggest_pauses(kws)
    assert len(out) == 1
    assert out[0].kind == "bid_adjust"
