import unittest
import os
import sys
import sqlite3

# Add project root to sys.path
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from config import settings
from storage import db

class TestBIPainPoints(unittest.TestCase):
    
    def setUp(self):
        # Use a temporary DB for testing
        self.test_db = "test_pain_points.db"
        settings.DB_PATH = self.test_db
        db.init_db()

    def tearDown(self):
        if os.path.exists(self.test_db):
            os.remove(self.test_db)

    def test_config_load(self):
        # Just check if settings has the attributes
        self.assertTrue(hasattr(settings, 'SUBREDDITS'))
        self.assertTrue(hasattr(settings, 'KEYWORDS'))
        print("Config load test passed.")

    def test_db_ops(self):
        # Test saving a post
        mock_post = {
            'id': 'test1',
            'title': 'Test Post',
            'body': 'This is a test body with pain point',
            'subreddit': 'testSub',
            'url': 'http://test.com',
            'score': 10,
            'created_utc': 123456789.0,
            'keywords_found': 'pain point'
        }
        db.save_post(mock_post)
        
        # Test retrieving
        conn = sqlite3.connect(self.test_db)
        cursor = conn.cursor()
        cursor.execute("SELECT * FROM posts WHERE id='test1'")
        row = cursor.fetchone()
        conn.close()
        
        self.assertIsNotNone(row)
        self.assertEqual(row[1], 'Test Post') # title
        print("DB Operations test passed.")

if __name__ == '__main__':
    unittest.main()
