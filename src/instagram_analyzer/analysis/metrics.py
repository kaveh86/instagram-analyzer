from statistics import median

def safe_rate(part, whole):
    if part is None or not whole:
        return None
    return part / whole


def add_rates(posts):
    for post in posts:
        reach = post["reach"]
        post["share_rate"] = safe_rate(post["shares"], reach)
        post["save_rate"] = safe_rate(post["saved"], reach)
        post["views_per_reach"] = safe_rate(post["views"], reach)
    return posts


def average_by(posts, group_key, value_key):
    groups = {}
    for post in posts:
        value = post.get(value_key)
        if value is None:
            continue
        groups.setdefault(post[group_key], []).append(value)
    return {group: sum(values) / len(values) for group, values in groups.items()}

def summary_by(posts, group_key, value_key):
    groups = {}
    for post in posts:
        value = post.get(value_key)
        if value is None:
            continue
        groups.setdefault(post[group_key], []).append(value)
    return {
        group: {
            "count": len(values),
            "mean": sum(values) / len(values),
            "median": median(values),
            "min": min(values),
            "max": max(values),
        }
        for group, values in groups.items()
    }

if __name__ == "__main__":
    from instagram_analyzer.analysis.data import load_posts

    posts = add_rates(load_posts())

    for field in ["reach", "share_rate", "save_rate", "views_per_reach"]:
        print(field)
        for group, s in summary_by(posts, "media_product_type", field).items():
             print(f"  {group}: count={s['count']}, mean={s['mean']:,.4f}, median={s['median']:,.4f}, min={s['min']:,.4f}, max={s['max']:,.4f}")


def find_suspicious(posts, max_views_per_reach=10):
    return [
        p for p in posts
        if p.get("views_per_reach") is not None
        and p["views_per_reach"] > max_views_per_reach
    ]

