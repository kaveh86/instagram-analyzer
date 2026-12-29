import os

import requests
from dotenv import load_dotenv

load_dotenv()

API_URL = "https://graph.facebook.com/v27.0"
FIELDS = "id,caption,media_type,media_product_type,timestamp,like_count,comments_count,permalink"


def get_all_media():
    token = os.getenv("INSTAGRAM_ACCESS_TOKEN")
    user_id = os.getenv("INSTAGRAM_USER_ID")

    url = f"{API_URL}/{user_id}/media"
    params = {"fields": FIELDS, "limit": 50, "access_token": token}
    posts = []

    while url:
        response = requests.get(url, params=params)
        response.raise_for_status()
        data = response.json()

        posts.extend(data["data"])
        url = data.get("paging", {}).get("next")
        params = None

    return posts


if __name__ == "__main__":
    posts = get_all_media()
    print(f"Got {len(posts)} posts")
    for post in posts[:3]:
        print(post["timestamp"], post["media_type"], post.get("like_count"), post.get("comments_count"))