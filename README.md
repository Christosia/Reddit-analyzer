# Reddit Analyzer

A Flask web app that lets you search any subreddit and get analytics on its posts — peak posting times, best times for engagement, and activity broken down by flair/tag.

---

## Features

- Search any public subreddit by name
- **Peak posting times** — see which hours of the day have the most posts
- **Engagement by time** — average score and comments by hour of day
- **Flair analytics** — engagement breakdown by post tag/flair

---

## Tech Stack

| Layer | Technology |
|---|---|
| Backend | Python 3, Flask 3.1 |
| Reddit data | PRAW 7.8 (Python Reddit API Wrapper) |
| Charts | Chart.js 4.4.1 (CDN) |
| Styling | Vanilla CSS with CSS custom properties |

---

## Project Structure

```
reddit_analyzer/
├── app.py                  # Flask app and routes
├── reddit/
│   ├── __init__.py
│   └── analytics.py        # All PRAW logic (subreddit fetching, analytics)
├── templates/
│   ├── base.html           # Shared layout (CSS, Chart.js, footer)
│   └── index.html          # Home / search page
├── static/
│   ├── css/
│   │   └── main.css        # All styles
│   └── js/
│       └── main.js         # Chart rendering and client-side logic
├── design/                 # Internal reference docs (gitignored)
│   ├── design.md           # Styling rules and component patterns
│   ├── PRAW_design.md      # PRAW API reference and endpoint log
│   ├── battery_storage_calculator(1).html   # Style reference
│   └── port_perry_solar_dashboard(1).html   # Style reference
├── requirements.txt
└── .gitignore
```

---

## Setup

### 1. Clone the repo

```bash
git clone https://github.com/Christosia/Reddit-analyzer.git
cd Reddit-analyzer
```

### 2. Create and activate virtual environment

```bash
python -m venv venv

# Windows (PowerShell)
venv\Scripts\activate

# macOS / Linux
source venv/bin/activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Get Reddit API credentials

1. Go to [reddit.com/prefs/apps](https://www.reddit.com/prefs/apps)
2. Click **"create another app"**
3. Set type to **script**, redirect URI to `http://localhost:8080`
4. Copy your `client_id` (under the app name) and `client_secret`

### 5. Create `praw.ini`

Create a file called `praw.ini` in the project root (it is gitignored):

```ini
[DEFAULT]
client_id=YOUR_CLIENT_ID
client_secret=YOUR_CLIENT_SECRET
user_agent=script:reddit_analyzer:v1.0 (by u/YOUR_USERNAME)
```

### 6. Run the app

```bash
python app.py
```

Open [http://127.0.0.1:5000](http://127.0.0.1:5000) in your browser.

---

## API / Data Source

Data is fetched from the Reddit API via [PRAW](https://praw.readthedocs.io/en/stable/) in **read-only mode**. No user authentication is required. Rate limit: 100 requests/minute on the free tier.

This app is for personal, non-commercial use in compliance with Reddit's [Responsible Builder Policy](https://support.reddithelp.com/hc/en-us/articles/42728983564564-Responsible-Builder-Policy).
