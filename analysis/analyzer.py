from storage import db
from config import settings
from collections import Counter
import logging

def analyze_pain_points():
    """
    Analyzes stored posts to find common pain points.
    For now, this simply counts the occurrence of keywords in the found posts.
    """
    posts = db.get_unanalyzed_posts()
    
    if not posts:
        logging.info("No new posts to analyze.")
        return

    logging.info(f"Analyzing {len(posts)} new posts...")
    
    keyword_counts = Counter()
    
    for post in posts:
        # post is a Row object, can be accessed like a dict
        found = post['keywords_found']
        if found:
            keywords = [k.strip() for k in found.split(',')]
            keyword_counts.update(keywords)
            
        # Mark as analyzed (todos: implement update in db.py or just leave it for now)
        # For this simple prototype, we might re-analyze or finding a way to mark them.
        # Let's just print stats for now.

    print("\n--- Pain Point Analysis Report ---")
    print(f"Total Posts Analyzed: {len(posts)}")
    print("Top Pain Points:")
    for kw, count in keyword_counts.most_common(10):
        print(f"  - {kw}: {count} mentions")
    print("----------------------------------\n")

if __name__ == "__main__":
    analyze_pain_points()
