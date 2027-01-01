from collections import Counter

from instagram_analyzer.analysis.compare import add_features, median_of, split_top
from instagram_analyzer.analysis.metrics import add_rates, find_suspicious

COMPARE_KEYS = ["reach", "share_rate", "save_rate", "skip_rate",
                "avg_watch_time_ms", "caption_length"]


def build_report(posts):
    posts = add_features(add_rates(posts))
    reels = [p for p in posts if p["media_product_type"] == "REELS"]
    bad_ids = {p["id"] for p in find_suspicious(reels)}
    good = [p for p in reels if p["id"] not in bad_ids]
    top, rest = split_top(good)
    return {
        "total_posts": len(posts),
        "reels": len(reels),
        "left_out": len(bad_ids),
        "top_count": len(top),
        "rest_count": len(rest),
        "compare": {
            key: {"top": median_of(top, key), "rest": median_of(rest, key)}
            for key in COMPARE_KEYS
        },
        "top_weekdays": Counter(p["weekday"] for p in top).most_common(3),
        "best_posts": [
            {"timestamp": p["timestamp"], "reach": p["reach"], "permalink": p["permalink"]}
            for p in top[:3]
        ],
    }