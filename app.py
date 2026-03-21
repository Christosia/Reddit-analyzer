from flask import Flask, render_template, request
from reddit.analytics import fetch_posts, peak_posting_times, engagement_by_hour, engagement_by_flair

app = Flask(__name__)


# ---------------------------------------------------------------------------
# Mock data — used when praw.ini credentials are not yet configured.
# Replace with real fetch_posts() call once credentials are available.
# ---------------------------------------------------------------------------
MOCK_POSTS = [
    {"hour": h % 24, "weekday": h % 7, "score": 100 + h * 15, "num_comments": 20 + h * 3,
     "flair": ["Discussion", "News", "No Flair", "Question", "Discussion", "News"][h % 6],
     "upvote_ratio": 0.90 + (h % 5) * 0.01}
    for h in range(120)
]


def get_analytics(subreddit_name):
    """
    Return analytics data for a subreddit.
    Falls back to MOCK_POSTS if credentials are not yet configured.
    """
    try:
        posts = fetch_posts(subreddit_name, limit=500, time_filter="month")
        if not posts:
            posts = MOCK_POSTS
            using_mock = True
        else:
            using_mock = False
    except Exception:
        posts = MOCK_POSTS
        using_mock = True

    return {
        "subreddit": subreddit_name,
        "post_count": len(posts),
        "using_mock": using_mock,
        "peak_times": peak_posting_times(posts),
        "by_hour": engagement_by_hour(posts),
        "by_flair": engagement_by_flair(posts),
    }


@app.route("/", methods=["GET", "POST"])
def index():
    data = None
    if request.method == "POST":
        subreddit_name = request.form.get("subreddit", "").strip().lstrip("r/")
        if subreddit_name:
            data = get_analytics(subreddit_name)
    return render_template("index.html", data=data)


if __name__ == "__main__":
    app.run(debug=True)
