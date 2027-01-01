from datetime import datetime
from statistics import median


def split_top(posts, key="reach", top_share=0.1):
    ranked = sorted(
        (p for p in posts if p.get(key) is not None),
        key=lambda p: p[key],
        reverse=True,
    )
    cut = max(1, round(len(ranked) * top_share))
    return ranked[:cut], ranked[cut:]


def add_features(posts):
    for post in posts:
        posted = datetime.strptime(post["timestamp"], "%Y-%m-%dT%H:%M:%S%z")
        post["weekday"] = posted.strftime("%A")
        post["hour_utc"] = posted.hour
        post["caption_length"] = len(post["caption"] or "")
    return posts


def median_of(posts, key):
    values = [p[key] for p in posts if p.get(key) is not None]
    return median(values) if values else None


if __name__ == "__main__":
    from collections import Counter

    from instagram_analyzer.analysis.data import load_posts
    from instagram_analyzer.analysis.metrics import add_rates, find_suspicious

    posts = add_features(add_rates(load_posts()))
    reels = [p for p in posts if p["media_product_type"] == "REELS"]

    bad = find_suspicious(reels)
    bad_ids = {p["id"] for p in bad}
    reels = [p for p in reels if p["id"] not in bad_ids]
    print(f"Left out {len(bad)} Reels with suspicious data")

    top, rest = split_top(reels)

    print(f"Top {len(top)} Reels vs the other {len(rest)}")
    for key in ["reach", "share_rate", "save_rate", "views_per_reach", "caption_length",
                "skip_rate", "avg_watch_time_ms"]:
        print(f"  {key}: top={median_of(top, key):,.4f}  rest={median_of(rest, key):,.4f}")

    print("Top Reels by weekday:", Counter(p["weekday"] for p in top).most_common())
    print("Top Reels by hour (UTC):", Counter(p["hour_utc"] for p in top).most_common())

    print("Other Reels by weekday:", Counter(p["weekday"] for p in rest).most_common())
    print("Other Reels by hour (UTC):", Counter(p["hour_utc"] for p in rest).most_common())
