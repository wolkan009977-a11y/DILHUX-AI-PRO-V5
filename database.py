import sqlite3

conn = sqlite3.connect("dilhux.db", check_same_thread=False)
conn.row_factory = sqlite3.Row
db = conn.cursor()

# Users
db.execute("""
CREATE TABLE IF NOT EXISTS users (
    id INTEGER PRIMARY KEY,
    name TEXT,
    username TEXT,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
)
""")

# Chat Memory
db.execute("""
CREATE TABLE IF NOT EXISTS memory (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    user_id INTEGER,
    role TEXT,
    content TEXT,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
)
""")

# Banned Users
db.execute("""
CREATE TABLE IF NOT EXISTS banned (
    user_id INTEGER PRIMARY KEY
)
""")

conn.commit()


def add_user(user_id, name, username):
    db.execute(
        "INSERT OR REPLACE INTO users(id,name,username) VALUES(?,?,?)",
        (user_id, name, username),
    )
    conn.commit()


def save_message(user_id, role, content):
    db.execute(
        "INSERT INTO memory(user_id,role,content) VALUES(?,?,?)",
        (user_id, role, content),
    )
    conn.commit()


def get_history(user_id, limit=10):
    rows = db.execute(
        """
        SELECT role,content
        FROM memory
        WHERE user_id=?
        ORDER BY id DESC
        LIMIT ?
        """,
        (user_id, limit),
    ).fetchall()

    rows = list(reversed(rows))
    return [{"role": r["role"], "content": r["content"]} for r in rows]
