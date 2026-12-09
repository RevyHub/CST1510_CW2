import sqlite3
from pathlib import Path

DATABASE_NAME = Path(__file__).resolve().parent / "covid.db"

def connect_db():
    conn = sqlite3.connect(DATABASE_NAME)
    conn.execute("PRAGMA foreign_keys = ON")
    return conn

def create_tables():
    conn = connect_db()
    cursor = conn.cursor()
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS users (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    username TEXT UNIQUE NOT NULL,
    password_hash TEXT NOT NULL
    )
    """)
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS favourites (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    user_id INTEGER NOT NULL,
    country TEXT NOT NULL,
    notes TEXT DEFAULT '',
    FOREIGN KEY(user_id) REFERENCES users(id)
    )
    """)
    conn.commit()
    conn.close()

def add_favourite(user_id, country, notes):
    conn = connect_db()
    cursor = conn.cursor()
    cursor.execute("""
    INSERT INTO favourites (
    user_id,
    country,
    notes
    )
    VALUES (?, ?, ?)
    """, (user_id, country, notes))
    conn.commit()
    conn.close()
    return True, "Favourite added"

def get_favourites(user_id):
    conn = connect_db()
    cursor = conn.cursor()
    cursor.execute("""
    SELECT id, country, notes
    FROM favourites
    WHERE user_id = ?
    """, (user_id,))
    results = cursor.fetchall()
    conn.close()
    return results

def update_favourite(user_id, favourite_id, notes):
    conn = connect_db()
    cursor = conn.cursor()
    cursor.execute("""
    UPDATE favourites
    SET notes = ?
    WHERE id = ? AND user_id = ?
    """, (notes, favourite_id, user_id))
    conn.commit()
    updated = cursor.rowcount
    conn.close()
    if updated > 0:
        return True, "Favourite updated successfully"
    return False, "Favourite not found"

def delete_favourite(user_id, favourite_id):
    conn = connect_db()
    cursor = conn.cursor()
    cursor.execute("""
    DELETE FROM favourites
    WHERE id = ? AND user_id = ?
    """, (favourite_id, user_id))
    conn.commit()
    deleted = cursor.rowcount
    conn.close()
    if deleted > 0:
        return True, "Favourite deleted successfully"
    return False, "Favourite not found"

if __name__ == "__main__":
    create_tables()
    print("Database and tables created successfully.")