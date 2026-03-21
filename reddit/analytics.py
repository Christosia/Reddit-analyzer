import praw
from collections import defaultdict
from datetime import datetime, timezone


def get_reddit_client():
    """Initialise a read-only PRAW Reddit instance using praw.ini credentials."""
    reddit = praw.Reddit("DEFAULT")
    reddit.read_only = True
    return reddit


def fetch_posts(subreddit_name, limit=500, time_filter="month"):
    """
    Fetch posts from a subreddit and return a list of post dicts.

    Filters out stickied posts (mod announcements).
    Uses .top() with time_filter for consistent, engagement-rich data.

    Args:
        subreddit_name: str — subreddit to fetch (without r/)
        limit: int — max posts to fetch (Reddit caps at ~1,000)
        time_filter: str — "hour"|"day"|"week"|"month"|"year"|"all"

    Returns:
        list of dicts with keys:
            hour, weekday, score, num_comments, flair, upvote_ratio
    """
    reddit = get_reddit_client()
    subreddit = reddit.subreddit(subreddit_name)

    posts = []
    for submission in subreddit.top(limit=limit, time_filter=time_filter):
        if submission.stickied:
            continue

        dt = datetime.fromtimestamp(submission.created_utc, tz=timezone.utc)
        posts.append({
            "hour": dt.hour,
            "weekday": dt.weekday(),      # 0=Monday … 6=Sunday
            "score": submission.score,
            "num_comments": submission.num_comments,
            "flair": submission.link_flair_text or "No Flair",
            "upvote_ratio": submission.upvote_ratio,
        })

    return posts


def peak_posting_times(posts):
    """
    Count posts by hour of day (UTC).

    Args:
        posts: list of dicts from fetch_posts()

    Returns:
        list of 24 ints — post count for each hour (index 0 = midnight UTC)
    """
    counts = [0] * 24
    for post in posts:
        counts[post["hour"]] += 1
    return counts


def engagement_by_hour(posts):
    """
    Calculate average score and average comment count for each hour of day.

    Args:
        posts: list of dicts from fetch_posts()

    Returns:
        dict with keys:
            "avg_score"    — list of 24 floats (avg score per hour)
            "avg_comments" — list of 24 floats (avg comments per hour)
    """
    score_totals = defaultdict(int)
    comment_totals = defaultdict(int)
    counts = defaultdict(int)

    for post in posts:
        h = post["hour"]
        score_totals[h] += post["score"]
        comment_totals[h] += post["num_comments"]
        counts[h] += 1

    avg_score = []
    avg_comments = []
    for h in range(24):
        n = counts[h]
        avg_score.append(round(score_totals[h] / n, 1) if n else 0)
        avg_comments.append(round(comment_totals[h] / n, 1) if n else 0)

    return {"avg_score": avg_score, "avg_comments": avg_comments}


def engagement_by_flair(posts):
    """
    Calculate average score and average comment count per flair/tag.

    Flairs with fewer than 3 posts are grouped into "Other" to avoid
    noise from rarely-used tags.

    Args:
        posts: list of dicts from fetch_posts()

    Returns:
        list of dicts sorted by avg_score descending, each with keys:
            flair, post_count, avg_score, avg_comments
    """
    flair_data = defaultdict(lambda: {"score": 0, "comments": 0, "count": 0})

    for post in posts:
        f = post["flair"]
        flair_data[f]["score"] += post["score"]
        flair_data[f]["comments"] += post["num_comments"]
        flair_data[f]["count"] += 1

    MIN_POSTS = 3
    results = []
    other = {"score": 0, "comments": 0, "count": 0}

    for flair, data in flair_data.items():
        if data["count"] < MIN_POSTS:
            other["score"] += data["score"]
            other["comments"] += data["comments"]
            other["count"] += data["count"]
        else:
            results.append({
                "flair": flair,
                "post_count": data["count"],
                "avg_score": round(data["score"] / data["count"], 1),
                "avg_comments": round(data["comments"] / data["count"], 1),
            })

    if other["count"] > 0:
        results.append({
            "flair": "Other",
            "post_count": other["count"],
            "avg_score": round(other["score"] / other["count"], 1),
            "avg_comments": round(other["comments"] / other["count"], 1),
        })

    results.sort(key=lambda x: x["avg_score"], reverse=True)
    return results
