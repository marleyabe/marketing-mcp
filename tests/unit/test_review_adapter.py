from ads2u_mcp.adapters.review_adapter import to_daily_review


def test_to_daily_review_maps_core_fields():
    raw = {
        "account": {"account_id": "acc1", "account_name": "ACME", "platform": "google"},
        "period": {"start": "2026-04-01", "end": "2026-04-07"},
        "performance": {
            "impressions": 1000, "clicks": 100, "spend": 500.0,
            "conversions": 10, "ctr": 0.1, "cpc": 5.0, "cpa": 50.0, "roas": 2.5,
        },
        "campaigns": [{"campaign_name": "c1"}, {"campaign_name": "c2"}],
        "keywords_top": [{"keyword_text": "shoes", "match_type": "broad", "campaign_name": "c1", "ad_group_name": "g1"}],
        "search_terms": {
            "top_by_spend_no_conv": [
                {"search_term": "free", "campaign_name": "c1", "spend": 100.0, "conversions": 0}
            ],
        },
        "budget": {"platform": "google", "monthly_budget": 1000, "currency": "BRL", "pct_consumed": 0.5, "days_elapsed_pct": 0.5},
        "signals": [{"code": "LOW_CTR", "severity": "warning", "message": "CTR below target"}],
    }
    review = to_daily_review(raw)
    assert review.account_id == "acc1"
    assert review.period_start == "2026-04-01"
    assert len(review.performance) == 1
    assert review.performance[0].platform == "google"
    assert review.top_campaigns == ["c1", "c2"]
    assert review.top_keywords[0].keyword == "shoes"
    assert review.wasted_search_terms[0].term == "free"
    assert review.signals[0].severity == "warn"
