import sqlite3
import json
from pathlib import Path

DB_PATH = Path(__file__).resolve().parent.parent / 'memory' / 'memory.db'

class SQLiteMemory:
    def __init__(self, db_path=DB_PATH):
        self.conn = sqlite3.connect(db_path, check_same_thread=False)
        self.create_tables()

    def create_tables(self):
        cursor = self.conn.cursor()
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS conversations (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                user_id TEXT NOT NULL,
                content TEXT NOT NULL,
                timestamp DATETIME DEFAULT CURRENT_TIMESTAMP,
                metadata TEXT
            )
        """)
        self.conn.commit()

    def store(self, data):
        cursor = self.conn.cursor()
        cursor.execute(
            "INSERT INTO conversations (user_id, content, metadata) VALUES (?, ?, ?)",
            (data["thread_id"], data["content"], json.dumps(data.get("metadata", {})))
        )
        self.conn.commit()

    def get_by_thread_id(self, thread_id):
        cursor = self.conn.cursor()
        cursor.execute(
            "SELECT content, timestamp, metadata FROM conversations WHERE user_id = ? ORDER BY timestamp DESC",
            (thread_id,)
        )
        results = cursor.fetchall()
        return [
            {
                "content": content,
                "timestamp": timestamp,
                "metadata": json.loads(metadata)
            }
            for content, timestamp, metadata in results
        ]

    def close(self):
        self.conn.close()

