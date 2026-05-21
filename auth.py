import sqlite3
import json
import os

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DB_PATH = os.path.join(BASE_DIR, "database", "users.db")

def register_user(username, pattern):
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    try:
        cursor.execute(
            "INSERT INTO users (username, pattern) VALUES (?, ?)",
            (username, json.dumps(pattern))
        )
        conn.commit()
        return "User registered successfully!"
    except sqlite3.IntegrityError:
        return "Username already exists!"
    finally:
        conn.close()

def login_user(username, pattern):
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    cursor.execute(
        "SELECT pattern FROM users WHERE username = ?",
        (username,)
    )
    row = cursor.fetchone()
    conn.close()
    if row and json.loads(row[0]) == pattern:
        return "Login successful!"
    return "Invalid username or pattern!"