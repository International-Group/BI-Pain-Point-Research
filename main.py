import schedule
import time
import logging
import sys
from crawler import reddit_client
from analysis import analyzer
from storage import db

def job():
    """The daily job execution."""
    logging.info("Starting daily crawl job...")
    reddit_client.run_crawler()
    analyzer.analyze_pain_points()
    logging.info("Job finished.")

def main():
    logging.basicConfig(
        level=logging.INFO,
        format='%(asctime)s - %(levelname)s - %(message)s',
        handlers=[
            logging.FileHandler("app.log"),
            logging.StreamHandler(sys.stdout)
        ]
    )

    # Initialize DB (idempotent)
    db.init_db()

    # Check for CLI args to run once
    if len(sys.argv) > 1 and sys.argv[1] == "--run-now":
        job()
        return

    logging.info("Scheduler started. Running daily at 09:00.")
    
    # Schedule the job every day at 09:00
    schedule.every().day.at("09:00").do(job)
    
    # Also run once on startup for demonstration/testing? 
    # Uncomment to run immediately on start:
    # job()

    while True:
        schedule.run_pending()
        time.sleep(60)

if __name__ == "__main__":
    main()
