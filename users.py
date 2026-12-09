class User:
    def __init__(self, user_id, username, password_hash):
        self.user_id = user_id
        self.username = username
        self.password_hash = password_hash

    def to_dict(self):
        return {
            "id": self.user_id,
            "username": self.username
        }

    def __str__(self):
        return f"User({self.username})"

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