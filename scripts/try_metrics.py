import os

import requests
from dotenv import load_dotenv

from instagram_analyzer.analysis.data import load_posts

load_dotenv()

API_URL = "https://graph.facebook.com/v27.0"
METRICS = [
    "ig_reels_avg_watch_time",
    "ig_reels_video_view_total_time",
    "reels_skip_rate",
    "likes",
    "comments",
    "reposts",
    "follows",
    "profile_visits",
]


def try_metric(media_id, metric):
    response = requests.get(
        f"{API_URL}/{media_id}/insights",
        params={"metric": metric, "access_token": os.getenv("INSTAGRAM_ACCESS_TOKEN")},
    )
    data = response.json()
    if "error" in data:
        return "no: " + data["error"]["message"][:60]
    item = data["data"][0]
    if item.get("values"):
        return f"yes: {item['values'][0]['value']}"
    return f"yes: {item.get('total_value', {}).get('value')}"


if __name__ == "__main__":
    posts = load_posts()
    newest = max(posts, key=lambda p: p["timestamp"])
    old = next(p for p in posts if "DAEKs0cvbTL" in p["permalink"])
    for post in [newest, old]:
        print(post["timestamp"], post["permalink"])
        for metric in METRICS:
            print(f"  {metric}: {try_metric(post['id'], metric)}")