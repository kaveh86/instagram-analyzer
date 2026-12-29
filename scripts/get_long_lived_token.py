import os

import requests
from dotenv import load_dotenv, set_key

ENV_FILE = ".env"

load_dotenv(ENV_FILE)

short_token = os.getenv("INSTAGRAM_ACCESS_TOKEN")
app_id = os.getenv("FACEBOOK_APP_ID")
app_secret = os.getenv("FACEBOOK_APP_SECRET")

url = "https://graph.facebook.com/v27.0/oauth/access_token"
params = {
    "grant_type": "fb_exchange_token",
    "client_id": app_id,
    "client_secret": app_secret,
    "fb_exchange_token": short_token,
}

response = requests.get(url, params=params)
data = response.json()

if response.status_code != 200:
    print("Error:", data)
else:
    long_token = data["access_token"]
    set_key(ENV_FILE, "INSTAGRAM_ACCESS_TOKEN", long_token)
    days = data.get("expires_in", 0) // 86400
    print(f"Saved a new long-lived token in .env. It lasts about {days} days.")