from instagram_analyzer.analysis.report import build_report


def make_post(i, reach, views):
    return {
        "id": str(i), "media_product_type": "REELS",
        "timestamp": "2026-01-06T15:00:00+0000", "caption": "hi",
        "permalink": f"https://example.com/{i}", "reach": reach, "views": views,
        "shares": 1, "saved": 1, "skip_rate": 30.0, "avg_watch_time_ms": 10000,
    }


def test_build_report_leaves_out_bad_data():
    posts = [make_post(i, reach=100 * i, views=150 * i) for i in range(1, 11)]
    posts.append(make_post(99, reach=10, views=5000))
    report = build_report(posts)
    assert report["reels"] == 11
    assert report["left_out"] == 1
    assert report["top_count"] == 1
    assert report["best_posts"][0]["reach"] == 1000