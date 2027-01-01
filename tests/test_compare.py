from instagram_analyzer.analysis.compare import add_features, median_of, split_top
from instagram_analyzer.analysis.metrics import find_suspicious


def test_split_top_takes_biggest_ten_percent():
    posts = [{"reach": r} for r in range(1, 11)]
    top, rest = split_top(posts)
    assert [p["reach"] for p in top] == [10]
    assert len(rest) == 9


def test_split_top_ignores_posts_without_reach():
    posts = [{"reach": 5}, {"reach": None}, {"reach": 3}]
    top, rest = split_top(posts)
    assert len(top) + len(rest) == 2


def test_add_features():
    posts = [{"timestamp": "2026-01-06T15:00:00+0000", "caption": "hello"}]
    add_features(posts)
    assert posts[0]["weekday"] == "Tuesday"
    assert posts[0]["hour_utc"] == 15
    assert posts[0]["caption_length"] == 5


def test_add_features_no_caption():
    posts = [{"timestamp": "2026-01-06T15:00:00+0000", "caption": None}]
    add_features(posts)
    assert posts[0]["caption_length"] == 0


def test_median_of_skips_none():
    posts = [{"x": 1}, {"x": None}, {"x": 3}]
    assert median_of(posts, "x") == 2


def test_find_suspicious():
    posts = [
        {"id": "ok", "views_per_reach": 1.6},
        {"id": "bad", "views_per_reach": 78.4},
        {"id": "none", "views_per_reach": None},
    ]
    assert [p["id"] for p in find_suspicious(posts)] == ["bad"]