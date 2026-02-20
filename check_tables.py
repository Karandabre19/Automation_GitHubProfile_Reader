import requests

SUPABASE_URL = "https://ytktsvlgmzwlssnrkban.supabase.co"
SUPABASE_KEY = "sb_publishable_gwxRmSDsJ2W2nWJfJtOJPQ_e6MzySk_"

headers = {
    "apikey": SUPABASE_KEY,
    "Authorization": f"Bearer {SUPABASE_KEY}"
}

# Get list of tables
response = requests.get(f"{SUPABASE_URL}/rest/v1/", headers=headers)
print(f"Status: {response.status_code}")
print(f"Response: {response.text}")
