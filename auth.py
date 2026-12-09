import bcrypt
from users import User
from database import connect_db

def generate_hash(password):
    password_bytes = password.encode()
    salt = bcrypt.gensalt()
    password_hash = bcrypt.hashpw(password_bytes, salt)
    return password_hash.decode()

def user_exists(username):
    conn = connect_db()
    cursor = conn.cursor()
    cursor.execute("""
    SELECT id FROM users WHERE username = ?
    """, (username,))
    result = cursor.fetchone()
    conn.close()
    return result is not None

def register_user(username, password):
    if user_exists(username):
        return False, "User already exists"
    password_hash = generate_hash(password)
    conn = connect_db()
    cursor = conn.cursor()
    cursor.execute("""
    INSERT INTO users (
    username,
    password_hash
    )
    VALUES (?, ?)
    """, (username, password_hash))
    conn.commit()
    conn.close()
    return True, "User registered successfully"

def login_user(username, password):
    conn = connect_db()
    cursor = conn.cursor()
    cursor.execute("""
    SELECT password_hash FROM users WHERE username = ?
    """, (username,))
    result = cursor.fetchone()
    conn.close()
    if result is None:
        return False, "User not found"
    stored_password_hash = result[0].encode()
    password_bytes = password.encode()
    if bcrypt.checkpw(password_bytes, stored_password_hash):
        return True, "Login successful"
    return False, "Invalid password"

def get_user(username):
    conn = connect_db()
    cursor = conn.cursor()
    cursor.execute("""
    SELECT id, username, password_hash
    FROM users
    WHERE username = ?
    """, (username,))
    result = cursor.fetchone()
    conn.close()
    if result is None:
        return None
    return User(result[0], result[1], result[2])