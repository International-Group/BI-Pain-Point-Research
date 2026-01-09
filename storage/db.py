import sqlite3
import logging
from config import settings

def get_connection():
    """Returns a connection to the SQLite database."""
    conn = sqlite3.connect(settings.DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn

def init_db():
    """Initializes the database schema."""
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS posts (
            id TEXT PRIMARY KEY,
            title TEXT,
            body TEXT,
            subreddit TEXT,
            url TEXT,
            score INTEGER,
            created_utc REAL,
            keywords_found TEXT,
            analyzed BOOLEAN DEFAULT 0,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    ''')
    conn.commit()
    conn.close()
    logging.info("Database initialized.")

def save_post(post_data):
    """
    Saves a post to the database.
    post_data: dict containing keys: id, title, body, subreddit, url, score, created_utc, keywords_found
    """
    conn = get_connection()
    cursor = conn.cursor()
    try:
        cursor.execute('''
            INSERT OR IGNORE INTO posts (id, title, body, subreddit, url, score, created_utc, keywords_found)
            VALUES (:id, :title, :body, :subreddit, :url, :score, :created_utc, :keywords_found)
        ''', post_data)
        conn.commit()
        if cursor.rowcount > 0:
            logging.info(f"Saved post: {post_data['title'][:30]}...")
    except sqlite3.Error as e:
        logging.error(f"Error saving post {post_data.get('id')}: {e}")
    finally:
        conn.close()

def get_unanalyzed_posts():
    """Retrieves posts that haven't been analyzed yet."""
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute('SELECT * FROM posts WHERE analyzed = 0')
    posts = cursor.fetchall()
    conn.close()
    return posts
