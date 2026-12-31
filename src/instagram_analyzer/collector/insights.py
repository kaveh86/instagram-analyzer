import os

import requests
from dotenv import load_dotenv

load_dotenv()

API_URL = "https://graph.facebook.com/v27.0"
METRICS = ["reach", "views", "saved", "shares", "total_interactions"]
REEL_METRICS = [
    "ig_reels_avg_watch_time",
    "ig_reels_video_view_total_time",
    "reels_skip_rate",
    "reposts",
]


def get_post_insights(media_id, metrics=METRICS):
    token = os.getenv("INSTAGRAM_ACCESS_TOKEN")
    url = f"{API_URL}/{media_id}/insights"
    params = {"metric": ",".join(metrics), "access_token": token}

    response = requests.get(url, params=params)
    if response.status_code != 200:
        message = response.json().get("error", {}).get("message")
        print(f"No insights for {media_id}: {message}")
        return None

    insights = {}
    for item in response.json()["data"]:
        if "values" in item:
            value = item["values"][0]["value"]
        else:
            value = item.get("total_value", {}).get("value")
        insights[item["name"]] = value
    return insights


if __name__ == "__main__":
    from instagram_analyzer.collector.media import get_all_media

    posts = get_all_media()
    for post in posts[:3]:
        print(post["timestamp"], get_post_insights(post["id"]))