"""
GitHub Profile Scraper using Playwright
Extracts basic information from a GitHub profile and stores it in Supabase
"""

import os
import json
from datetime import datetime
from playwright.sync_api import sync_playwright
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# Supabase configuration (set these in .env file)
SUPABASE_URL = os.getenv("SUPABASE_URL", "")
SUPABASE_KEY = os.getenv("SUPABASE_KEY", "")

# GitHub profile URL to scrape
GITHUB_PROFILE_URL = "https://github.com/Karandabre19"


def store_in_supabase(data):
    """Store profile data in Supabase."""
    try:
        from supabase import create_client, Client
        
        if not SUPABASE_URL or not SUPABASE_KEY:
            raise ValueError("Supabase credentials not configured!")
            
        supabase: Client = create_client(SUPABASE_URL, SUPABASE_KEY)
        
        # Insert/upsert data into Supabase
        response = supabase.table("github_profiles").upsert({
            "username": data.get("username"),
            "name": data.get("name"),
            "bio": data.get("bio"),
            "followers_count": data.get("followers_count"),
            "following_count": data.get("following_count"),
            "repositories_count": data.get("repositories_count"),
            "scraped_at": data.get("scraped_at")
        }).execute()
        
        print("✅ Data stored in Supabase successfully!")
        return True
        
    except Exception as e:
        print(f"❌ Error storing in Supabase: {e}")
        return False


def scrape_github_profile(url):
    print(f"🚀 Starting GitHub profile scraper...")
    print(f"📌 Target URL: {url}")
    
    profile_data = {
        "username": "",
        "name": "",
        "bio": "",
        "followers_count": 0,
        "following_count": 0,
        "repositories_count": 0,
        "scraped_at": datetime.now().isoformat()
    }
    
    with sync_playwright() as p:
        # Launch browser (headless by default)
        browser = p.chromium.launch(headless=True)
        page = browser.new_page()
        
        print("🌐 Navigating to GitHub profile...")
        page.goto(url, wait_until="networkidle", timeout=30000)
        
        # Wait for page to load
        page.wait_for_timeout(2000)
        
        # Extract username from URL
        profile_data["username"] = url.rstrip("/").split("/")[-1]
        print(f"👤 Username: {profile_data['username']}")
        
        try:
            # Extract name
            name_selectors = [
                "h1 span.name",
                ".vcard-names .p-name",
                ".profile-header-name h1 span",
                "h1.p-name"
            ]
            for selector in name_selectors:
                try:
                    name_element = page.locator(selector).first
                    if name_element.is_visible():
                        profile_data["name"] = name_element.inner_text().strip()
                        if profile_data["name"]:
                            print(f"📛 Name: {profile_data['name']}")
                            break
                except:
                    continue
        except Exception as e:
            print(f"⚠️ Could not extract name: {e}")
        
        try:
            # Extract bio
            bio_elements = page.locator(".js-profile-editable-area .user-profile-bio").all()
            if bio_elements:
                profile_data["bio"] = bio_elements[0].inner_text().strip()
                print(f"📝 Bio: {profile_data['bio']}")
        except Exception as e:
            print(f"⚠️ Could not extract bio: {e}")
        
        try:
            # Extract followers count
            followers_element = page.locator('a[href$="?tab=followers"] span').first
            if followers_element.is_visible():
                followers_text = followers_element.inner_text().strip()
                profile_data["followers_count"] = parse_count(followers_text)
                print(f"👥 Followers: {profile_data['followers_count']}")
        except Exception as e:
            print(f"⚠️ Could not extract followers: {e}")
        
        try:
            # Extract following count
            following_element = page.locator('a[href$="?tab=following"] span').first
            if following_element.is_visible():
                following_text = following_element.inner_text().strip()
                profile_data["following_count"] = parse_count(following_text)
                print(f"👥 Following: {profile_data['following_count']}")
        except Exception as e:
            print(f"⚠️ Could not extract following: {e}")
        
        try:
            # Extract repositories count
            repos_element = page.locator('a[href$="?tab=repositories"] span').first
            if repos_element.is_visible():
                repos_text = repos_element.inner_text().strip()
                profile_data["repositories_count"] = parse_count(repos_text)
                print(f"📚 Repositories: {profile_data['repositories_count']}")
        except Exception as e:
            print(f"⚠️ Could not extract repositories: {e}")
        
        browser.close()
    
    print("\n📊 Profile Data Extracted:")
    print(json.dumps(profile_data, indent=2))
    
    return profile_data


def parse_count(text):
    """Parse count from text (e.g., '1.2k' -> 1200)."""
    if not text:
        return 0
    
    text = text.strip().replace(",", "")
    
    if "k" in text.lower():
        return int(float(text.lower().replace("k", "")) * 1000)
    elif "m" in text.lower():
        return int(float(text.lower().replace("m", "")) * 1000000)
    else:
        try:
            return int(text)
        except ValueError:
            return 0


def main():
    """Main function to run the scraper."""
    print("=" * 50)
    print("GitHub Profile Scraper")
    print("=" * 50)
    
    # Scrape the profile
    profile_data = scrape_github_profile(GITHUB_PROFILE_URL)
    
    # Store in Supabase only
    if not SUPABASE_URL or not SUPABASE_KEY:
        print("❌ Supabase credentials not configured!")
        print("Please set SUPABASE_URL and SUPABASE_KEY in .env file")
        return None
        
    success = store_in_supabase(profile_data)
    
    if success:
        print("\n✅ Scraping completed successfully!")
    else:
        print("\n❌ Failed to store data in Supabase!")
    
    return profile_data


if __name__ == "__main__":
    main()
