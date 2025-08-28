# database.py
import sqlite3

DB_NAME = "chat.db"

def get_connection():
    return sqlite3.connect(DB_NAME)

def create_database():
    with get_connection() as conn:
        cursor = conn.cursor()
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS messages (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                user_message TEXT,
                bot_message TEXT,
                timestamp TEXT
            )
        ''')
        conn.commit()

def insert_message(user_message, bot_message, timestamp):
    with get_connection() as conn:
        cursor = conn.cursor()
        cursor.execute('''
            INSERT INTO messages (user_message, bot_message, timestamp)
            VALUES (?, ?, ?)
        ''', (user_message, bot_message, timestamp))
        conn.commit()

def load_messages():
    with get_connection() as conn:
        cursor = conn.cursor()
        cursor.execute("SELECT user_message, bot_message, timestamp FROM messages ORDER BY id ASC")
        rows = cursor.fetchall()
    return [
        {"user_message": row[0], "bot_message": row[1], "timestamp": row[2]}
        for row in rows
    ]

if __name__ == '__main__':
    create_database()
