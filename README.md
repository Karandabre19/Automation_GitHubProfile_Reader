# GitHub Profile Scraper

A Python script using Playwright to extract basic information from a GitHub profile and store it in **Supabase only**.

## Profile Scraped
- **URL**: https://github.com/shantanujain18

## Data Extracted
- ✅ Username: shantanujain18
- ✅ Name: (empty - not set on profile)
- ✅ Bio: "Learning to build full-stack websites using Django"
- ✅ Followers: 2
- ✅ Following: 3
- ✅ Repositories: 25

---

## How to Run

### 1. Install Dependencies

```
bash
cd github-scraper
pip install -r requirements.txt
```

### 2. Install Playwright Browsers

```
bash
playwright install chromium
```

### 3. SET UP SUPABASE TABLE (REQUIRED)

Before running the scraper, you MUST create the table in Supabase:

1. Go to **Supabase Dashboard**: https://supabase.com/dashboard
2. Select your project
3. Go to **SQL Editor** (left sidebar)
4. Copy and paste the entire contents of `supabase_setup.sql`
5. Click **Run**

This will create the `github_profiles` table needed by the scraper.

### 4. Run the Scraper

```
bash
python scraper.py
```

### 5. View the Data in Supabase

1. Go to **Supabase Dashboard**
2. Go to **Table Editor** (left sidebar)
3. Select `github_profiles` table
4. You should see the scraped data!

---

## Supabase Setup

The `.env` file should contain:

```
SUPABASE_URL=https://ytktsvlgmzwlssnrkban.supabase.co
SUPABASE_KEY=your_api_key_here
```

**Important**: The table must be created in Supabase first using the SQL in `supabase_setup.sql`. The API key doesn't have table creation permissions.

---

## Assumptions Made

1. **GitHub Page Structure**: Assumes the standard GitHub profile page structure
2. **Network Stability**: Assumes stable internet connection
3. **Public Profile**: Target profile is public and accessible
4. **Rate Limiting**: No explicit handling for GitHub's rate limiting
5. **Headless Mode**: Browser runs in headless mode

---

## Improvements with More Time

1. Error handling with retry logic
2. Anti-detection measures (delays, user-agent rotation)
3. Authentication support for private profiles
4. CLI enhancements for multiple profiles
5. Scheduling for automatic updates
6. Async Playwright for faster scraping

---

## Project Structure

```
github-scraper/
├── .env                 # Supabase credentials
├── .gitignore          # Git ignore rules
├── README.md           # This file
├── INTERVIEW_GUIDE.md  # Interview explanation
├── requirements.txt    # Python dependencies
├── scraper.py         # Main scraping script
├── supabase_setup.sql  # SQL to create Supabase table
└── query_db.py        # Query helper (legacy)
```

---

## Tech Stack

- **Python 3.x**
- **Playwright** - Browser automation
- **Supabase** - Cloud database
- **python-dotenv** - Environment variables

---

## License

MIT License
