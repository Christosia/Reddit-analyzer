"""
Custom exceptions for the Reddit Analyzer data layer.

Hierarchy:
    RedditAnalyzerError                  ← base for all app exceptions
    ├── CredentialsError                 ← praw.ini missing or malformed
    ├── NetworkError                     ← no response received (connection failure)
    └── RedditAPIError                   ← Reddit API returned an HTTP error
        ├── BadRequestError    (400)
        ├── UnauthorizedError  (401)
        ├── ForbiddenError     (403)
        ├── NotFoundError      (404)
        ├── RateLimitError     (429)
        └── ServerError        (5xx)
"""


class RedditAnalyzerError(Exception):
    """Base exception for all Reddit Analyzer errors."""


class CredentialsError(RedditAnalyzerError):
    """Raised when praw.ini is missing, malformed, or has missing fields."""


class NetworkError(RedditAnalyzerError):
    """Raised when a network-level failure occurs before a response is received."""


class RedditAPIError(RedditAnalyzerError):
    """
    Raised when the Reddit API returns an HTTP error response.

    Attributes:
        status_code (int | None): The HTTP status code, if available.
    """

    def __init__(self, message, status_code=None):
        super().__init__(message)
        self.status_code = status_code


class BadRequestError(RedditAPIError):
    """400 — Malformed request. Usually an invalid subreddit name format."""

    def __init__(self, message="Bad request — check the subreddit name."):
        super().__init__(message, status_code=400)


class UnauthorizedError(RedditAPIError):
    """401 — Reddit API credentials are invalid or expired."""

    def __init__(self, message="Reddit API credentials are invalid or expired. Check praw.ini."):
        super().__init__(message, status_code=401)


class ForbiddenError(RedditAPIError):
    """403 — Access denied. The subreddit is private, banned, or quarantined."""

    def __init__(self, message="Access denied. The subreddit may be private, banned, or quarantined."):
        super().__init__(message, status_code=403)


class NotFoundError(RedditAPIError):
    """404 — The subreddit does not exist."""

    def __init__(self, message="Subreddit not found. Check the spelling and try again."):
        super().__init__(message, status_code=404)


class RateLimitError(RedditAPIError):
    """
    429 — Reddit API rate limit exceeded.

    Attributes:
        retry_after (str | None): Seconds to wait before retrying, from the
                                  'Retry-After' response header (if present).
    """

    def __init__(
        self,
        message="Reddit API rate limit exceeded. Please wait before retrying.",
        retry_after=None,
    ):
        super().__init__(message, status_code=429)
        self.retry_after = retry_after


class ServerError(RedditAPIError):
    """5xx — Reddit server error (500, 502, 503, 504, 520, 522)."""

    def __init__(
        self,
        message="Reddit is experiencing server issues. Please try again later.",
        status_code=500,
    ):
        super().__init__(message, status_code=status_code)
