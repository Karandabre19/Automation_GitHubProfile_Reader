import requests
import json
from datetime import datetime

# Supabase credentials
SUPABASE_URL = "https://ytktsvlgmzwlssnrkban.supabase.co"
SUPABASE_KEY = "sb_publishable_gwxRmSDsJ2W2nWJfJtOJPQ_e6MzySk_"

# Data to insert
data = {
    "username": "shantanujain18",
    "name": "",
    "bio": "Learning to build full-stack websites using Django",
    "followers_count": 2,
    "following_count": 3,
    "repositories_count": 25,
    "scraped_at": datetime.now().isoformat()
}

# Headers
headers = {
    "apikey": SUPABASE_KEY,
    "Authorization": f"Bearer {SUPABASE_KEY}",
    "Content-Type": "application/json",
    "Prefer": "return=minimal"
}

# Try to insert
url = f"{SUPABASE_URL}/rest/v1/github_profiles"
response = requests.post(url, headers=headers, json=data)

print(f"Status: {response.status_code}")
print(f"Response: {response.text}")
