import os

import requests
from dotenv import load_dotenv

load_dotenv()  # reads .env into environment variables

token = os.getenv("INSTAGRAM_ACCESS_TOKEN")
user_id = os.getenv("INSTAGRAM_USER_ID")

url = f"https://graph.facebook.com/v27.0/{user_id}"
params = {
    "fields": "username,followers_count,media_count",
    "access_token": token,
}

response = requests.get(url, params=params)
print(response.status_code)
print(response.json())