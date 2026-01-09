import praw
import logging
import time
from config import settings
from storage import db

def get_reddit_instance():
    """Returns a PRAW Reddit instance."""
    return praw.Reddit(
        client_id=settings.client_id,
        client_secret=settings.client_secret,
        user_agent=settings.user_agent
    )

def fetch_posts(subreddit_name, keywords, limit=10):
    """
    Fetches posts from a subreddit that match the keywords.
    Note: Reddit search API is used here.
    """
    reddit = get_reddit_instance()
    subreddit = reddit.subreddit(subreddit_name)
    found_posts = []

    logging.info(f"Scanning r/{subreddit_name} for keywords: {keywords}")

    # Approach 1: Search in subreddit (good for finding historical pain points)
    # Combining keywords with OR for a single query might be more efficient
    # Query: "pain point" OR "struggle" ...
    # However, Reddit search has limits. Let's do a simple approach: fetch new/hot and filter, 
    # OR use search(q=...)
    
    # Let's try constructing a query string for search
    # We join keywords with OR. 
    # Note: query length might be limited.
    query = " OR ".join([f'"{k}"' for k in keywords])
    
    try:
        # Search for recent relevant posts
        for submission in subreddit.search(query, sort='new', limit=limit):
            # Double check if any keyword is actually in title or selftext (search can be fuzzy)
            text_content = (submission.title + " " + submission.selftext).lower()
            matched_keywords = [k for k in keywords if k.lower() in text_content]
            
            if matched_keywords:
                post_data = {
                    'id': submission.id,
                    'title': submission.title,
                    'body': submission.selftext,
                    'subreddit': subreddit_name,
                    'url': submission.url,
                    'score': submission.score,
                    'created_utc': submission.created_utc,
                    'keywords_found': ", ".join(matched_keywords)
                }
                found_posts.append(post_data)
                
    except Exception as e:
        logging.error(f"Error fetching from r/{subreddit_name}: {e}")

    return found_posts

def run_crawler():
    """Main crawler execution function."""
    db.init_db()
    
    for sub in settings.SUBREDDITS:
        logging.info(f"Starting crawl for r/{sub}")
        posts = fetch_posts(sub, settings.KEYWORDS, limit=20)
        logging.info(f"Found {len(posts)} relevant posts in r/{sub}")
        
        for post in posts:
            db.save_post(post)
            
    logging.info("Crawl finished.")

if __name__ == "__main__":
    logging.basicConfig(level=logging.INFO)
    run_crawler()
