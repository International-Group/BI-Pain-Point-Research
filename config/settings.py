import os
try:
    from dotenv import load_dotenv
    load_dotenv()
except ImportError:
    print("Warning: python-dotenv not installed. Environment variables from .env will not be loaded.")

# Reddit API Credentials
client_id = os.getenv("REDDIT_CLIENT_ID")
client_secret = os.getenv("REDDIT_CLIENT_SECRET")
user_agent = os.getenv("REDDIT_USER_AGENT", "python:bi-pain-point-research:v0.1 (by /u/yourusername)")

# Target Subreddits
SUBREDDITS = [
    "BusinessIntelligence",
    "DataEngineering",
    "datascience",
    "PowerBI",
    "Tableau"
]

# Keywords to search for (pain points context)
KEYWORDS = [
    "pain point",
    "struggle",
    "hate",
    "difficult",
    "annoying",
    "problem",
    "sucks",
    "data visualization",
    "data warehouse",
    "dashboard",
    "slow",
    "expensive",
    "complicated"
]

# Database Path
DB_PATH = "pain_points.db"
