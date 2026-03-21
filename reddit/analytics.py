import praw
from datetime import datetime, timezone


def get_reddit_client():
    """Initialise a read-only PRAW Reddit instance using praw.ini credentials."""
    reddit = praw.Reddit("DEFAULT")
    reddit.read_only = True
    return reddit


# Analytics functions will be added here as each feature is built.
# Planned:
#   - fetch_posts(subreddit_name, limit)  → raw post data
#   - peak_posting_times(posts)           → post count by hour
#   - engagement_by_hour(posts)           → avg score + comments by hour
#   - engagement_by_flair(posts)          → avg score + comments by flair
