import sqlite3
import os

os.makedirs("database", exist_ok=True)

DB_PATH = "database/chat_history.db"

def create_table():

    conn = sqlite3.connect(DB_PATH)

    cursor = conn.cursor()

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS chats (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        user_message TEXT,
        bot_response TEXT
    )
    """)

    conn.commit()
    conn.close()


def save_chat(user_message, bot_response):

    conn = sqlite3.connect(DB_PATH)

    cursor = conn.cursor()

    cursor.execute("""
    INSERT INTO chats
    (user_message, bot_response)
    VALUES (?,?)
    """, (user_message, bot_response))

    conn.commit()
    conn.close()

def get_chat_history():

    conn = sqlite3.connect(DB_PATH)

    cursor = conn.cursor()

    cursor.execute("""
    SELECT id, user_message, bot_response
    FROM chats
    ORDER BY id DESC
    LIMIT 10
    """)

    rows = cursor.fetchall()

    conn.close()

    return rows
def clear_chat_history():

    conn = sqlite3.connect(DB_PATH)

    cursor = conn.cursor()

    cursor.execute("DELETE FROM chats")

    conn.commit()

    conn.close()