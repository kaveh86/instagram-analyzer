import pytest

from instagram_analyzer.analysis.metrics import add_rates, safe_rate, summary_by


def test_safe_rate_divides():
    assert safe_rate(5, 100) == pytest.approx(0.05)


def test_safe_rate_no_reach_returns_none():
    assert safe_rate(5, 0) is None
    assert safe_rate(5, None) is None


def test_safe_rate_missing_part_returns_none():
    assert safe_rate(None, 100) is None


def test_add_rates():
    posts = [{"reach": 200, "shares": 10, "saved": 4, "views": 300}]
    add_rates(posts)
    assert posts[0]["share_rate"] == pytest.approx(0.05)
    assert posts[0]["save_rate"] == pytest.approx(0.02)
    assert posts[0]["views_per_reach"] == pytest.approx(1.5)


def test_add_rates_post_without_insights():
    posts = [{"reach": None, "shares": None, "saved": None, "views": None}]
    add_rates(posts)
    assert posts[0]["share_rate"] is None


def test_summary_by_groups_and_skips_none():
    posts = [
        {"type": "REELS", "reach": 100},
        {"type": "REELS", "reach": 300},
        {"type": "REELS", "reach": None},
        {"type": "FEED", "reach": 50},
    ]
    result = summary_by(posts, "type", "reach")
    assert result["REELS"]["count"] == 2
    assert result["REELS"]["mean"] == 200
    assert result["REELS"]["median"] == 200
    assert result["REELS"]["min"] == 100
    assert result["REELS"]["max"] == 300
    assert result["FEED"]["count"] == 1