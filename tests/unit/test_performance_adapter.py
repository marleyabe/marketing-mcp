from ads2u_mcp.adapters.performance_adapter import aggregate_daily_rows


def test_aggregates_daily_rows():
    rows = [
        {"impressions": 100, "clicks": 10, "spend": 50.0, "conversions": 2.0},
        {"impressions": 200, "clicks": 20, "spend": 100.0, "conversions": 4.0},
    ]
    digest = aggregate_daily_rows(rows, platform="google")
    assert digest.platform == "google"
    assert digest.impressions == 300
    assert digest.clicks == 30
    assert digest.spend == 150.0
    assert digest.conversions == 6.0
    assert digest.ctr == round(30 / 300, 4)
    assert digest.cpc == round(150 / 30, 2)
    assert digest.cpa == round(150 / 6, 2)


def test_aggregate_handles_empty():
    digest = aggregate_daily_rows([], platform="meta")
    assert digest.impressions == 0
    assert digest.cpa is None
    assert digest.ctr == 0.0
