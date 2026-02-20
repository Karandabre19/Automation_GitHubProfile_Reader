# Interview Explanation Guide

## What This Project Does

This is an automation script that:
1. Opens a web browser (using Playwright)
2. Goes to a GitHub profile page
3. Extracts information from the page
4. Saves the data to a database

---

## Key Concepts Explained Simply

### Playwright
- **What**: A tool that controls a web browser automatically
- **Why**: To scrape websites that need JavaScript to load
- **Like**: A robot that can click buttons and read web pages

### Web Scraping
- **What**: Automatically collecting data from websites
- **Why**: To get public profile information without using APIs

### Database Storage
- **Supabase**: A cloud database service (like Google Drive for databases)

---

## What The Code Does (Line by Line)

```
python
# 1. Import libraries we need
from playwright.sync_api import sync_playwright

# 2. Start browser
browser = p.chromium.launch(headless=True)

# 3. Open a new page
page = browser.new_page()

# 4. Go to GitHub profile
page.goto("https://github.com/shantanujain18")

# 5. Find and read the bio
bio = page.locator(".user-profile-bio").inner_text()

# 6. Find follower count
followers = page.locator('a[href$="?tab=followers"] span').inner_text()

# 7. Save to database
store_in_sqlite(data)
```

---

## Interview Talking Points

### 1. Why Playwright?
> "I used Playwright because it's more reliable than other scrapers. It actually loads the web page in a real browser, so it can handle JavaScript-heavy sites like GitHub."

### 2. Why not use GitHub API?
> "The requirement was to NOT use the GitHub API, so I used web scraping instead. This also works for any public profile without authentication."

### 3. How does the data storage work?
> "I implemented a fallback system - it tries to store in Supabase (cloud), but if that fails, it automatically saves to SQLite (local file). This makes the script more robust."

### 4. What would you improve?
> "With more time, I'd add:
- Error handling with retry logic
- Support for multiple profiles
- Scheduling for automatic updates"

---

## Quick Demo Commands

Show it working:
```
bash
python scraper.py
```

Show the data:
```
bash
python query_db.py
```

---

## Key Files to Mention

- `scraper.py` - Main script
- `requirements.txt` - Dependencies
- `README.md` - Documentation

---

## You're Ready! 

You built:
1. A working web scraper
2. Dual storage (Supabase + SQLite)
3. Error handling
4. Clean code with comments

This shows you understand:
- Python programming
- Web automation
- Database concepts
- API integrations
- Problem solving

Good luck with your interview! 🚀
