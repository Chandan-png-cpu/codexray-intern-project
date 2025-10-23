import sqlite3
import os
from datetime import datetime

# Database path
DB_PATH = os.path.join(os.path.dirname(__file__), "..", "codexray.db")

def get_conn():
    conn = sqlite3.connect(DB_PATH, check_same_thread=False)
    conn.row_factory = sqlite3.Row
    return conn


def init_db():
    conn = get_conn()
    cur = conn.cursor()

    # Create users table
    cur.execute("""
    CREATE TABLE IF NOT EXISTS users (
        username TEXT PRIMARY KEY,
        password_hash BLOB,
        created_at TEXT
    )
    """)

    # Create sessions table
    cur.execute("""
    CREATE TABLE IF NOT EXISTS sessions (
        session_id TEXT PRIMARY KEY,
        username TEXT,
        created_at TEXT
    )
    """)

    # Create metrics table
    cur.execute("""
    CREATE TABLE IF NOT EXISTS metrics (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        timestamp TEXT,
        cpu REAL,
        memory REAL
    )
    """)

    # Create alerts table
    cur.execute("""
    CREATE TABLE IF NOT EXISTS alerts (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        timestamp TEXT,
        type TEXT,
        value REAL,
        message TEXT
    )
    """)

    conn.commit()
    conn.close()


def insert_user(username, password_hash):
    conn = get_conn()
    cur = conn.cursor()
    cur.execute(
        "INSERT INTO users(username, password_hash, created_at) VALUES (?, ?, ?)",
        (username, password_hash, datetime.utcnow().isoformat()),
    )
    conn.commit()
    conn.close()


def get_user(username):
    conn = get_conn()
    cur = conn.cursor()
    cur.execute("SELECT * FROM users WHERE username = ?", (username,))
    row = cur.fetchone()
    conn.close()
    return row


def insert_session(session_id, username):
    conn = get_conn()
    cur = conn.cursor()
    cur.execute(
        "INSERT INTO sessions(session_id, username, created_at) VALUES (?, ?, ?)",
        (session_id, username, datetime.utcnow().isoformat()),
    )
    conn.commit()
    conn.close()


def get_session(session_id):
    conn = get_conn()
    cur = conn.cursor()
    cur.execute("SELECT * FROM sessions WHERE session_id = ?", (session_id,))
    row = cur.fetchone()
    conn.close()
    return row


def delete_session(session_id):
    conn = get_conn()
    cur = conn.cursor()
    cur.execute("DELETE FROM sessions WHERE session_id = ?", (session_id,))
    conn.commit()
    conn.close()


def insert_metric(cpu, memory):
    conn = get_conn()
    cur = conn.cursor()
    cur.execute(
        "INSERT INTO metrics(timestamp, cpu, memory) VALUES (?, ?, ?)",
        (datetime.utcnow().isoformat(), cpu, memory),
    )
    conn.commit()
    conn.close()


def get_last_n_metrics(n=10):
    conn = get_conn()
    cur = conn.cursor()
    cur.execute("SELECT * FROM metrics ORDER BY id DESC LIMIT ?", (n,))
    rows = cur.fetchall()
    conn.close()
    return [dict(r) for r in reversed(rows)]


def insert_alert(type_, value, message):
    conn = get_conn()
    cur = conn.cursor()
    cur.execute(
        "INSERT INTO alerts(timestamp, type, value, message) VALUES (?, ?, ?, ?)",
        (datetime.utcnow().isoformat(), type_, value, message),
    )
    conn.commit()
    conn.close()


def get_all_alerts():
    conn = get_conn()
    cur = conn.cursor()
    cur.execute("SELECT * FROM alerts ORDER BY id ASC")
    rows = cur.fetchall()
    conn.close()
    return [dict(r) for r in rows]


def get_last_n_alerts(n=5):
    conn = get_conn()
    cur = conn.cursor()
    cur.execute("SELECT * FROM alerts ORDER BY id DESC LIMIT ?", (n,))
    rows = cur.fetchall()
    conn.close()
    return [dict(r) for r in reversed(rows)]


def count_alerts_by_type():
    conn = get_conn()
    cur = conn.cursor()
    cur.execute("SELECT type, COUNT(*) as cnt FROM alerts GROUP BY type")
    rows = cur.fetchall()
    conn.close()
    return {r["type"]: r["cnt"] for r in rows}
