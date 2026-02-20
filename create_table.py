import requests

SUPABASE_URL = "https://ytktsvlgmzwlssnrkban.supabase.co"
SUPABASE_KEY = "sb_publishable_gwxRmSDsJ2W2nWJfJtOJPQ_e6MzySk_"

# SQL to create table
sql = """
CREATE TABLE IF NOT EXISTS github_profiles (
    id BIGSERIAL PRIMARY KEY,
    username TEXT UNIQUE NOT NULL,
    name TEXT,
    bio TEXT,
    followers_count INTEGER,
    following_count INTEGER,
    repositories_count INTEGER,
    scraped_at TIMESTAMP WITH TIME ZONE DEFAULT NOW()
);
"""

headers = {
    "apikey": SUPABASE_KEY,
    "Authorization": f"Bearer {SUPABASE_KEY}",
    "Content-Type": "application/json",
    "Prefer": "return=minimal"
}

# Try to execute SQL via pg_catalog
response = requests.post(
    f"{SUPABASE_URL}/rest/v1/rpc/exec_sql",
    headers=headers,
    json={"query": sql}
)

print(f"Status: {response.status_code}")
print(f"Response: {response.text}")

# Alternative: try using postgrest endpoint differently
# Try direct SQL execution
response2 = requests.post(
    f"{SUPABASE_URL}/rest/v1/",
    headers=headers,
    json={"sql": sql}
)
print(f"\nAlternative Status: {response2.status_code}")
print(f"Alternative Response: {response2.text}")
