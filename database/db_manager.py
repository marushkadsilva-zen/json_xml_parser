import sqlite3
import os

DB_FOLDER = "database"
DB_NAME = "app.db"
DB_PATH = os.path.join(DB_FOLDER, DB_NAME)


def get_connection():
    return sqlite3.connect(DB_PATH)


def initialize_database():
    if not os.path.exists(DB_FOLDER):
        os.makedirs(DB_FOLDER)

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER,
            name TEXT,
            score INTEGER,
            status TEXT
        )
    """)

    conn.commit()
    conn.close()


def insert_user(user):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        INSERT INTO users (id, name, score, status)
        VALUES (?, ?, ?, ?)
    """, (
        user["id"],
        user["name"],
        user["score"],
        user["status"]
    ))

    conn.commit()
    conn.close()


def get_total_records():
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("SELECT COUNT(*) FROM users")
    total = cursor.fetchone()[0]

    conn.close()
    return total


def get_status_counts():
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT status, COUNT(*)
        FROM users
        GROUP BY status
    """)

    result = dict(cursor.fetchall())

    conn.close()
    return result


def clear_users_table():
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("DELETE FROM users")
    conn.commit()
    conn.close()

def get_average_score():
    """
    Returns average score of all users in database.
    """
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("SELECT AVG(score) FROM users")
    avg_score = cursor.fetchone()[0]

    conn.close()

    # Handle empty table case
    return round(avg_score, 2) if avg_score is not None else 0
