# app/utils_db.py
import sqlite3
from datetime import datetime

def init_db(db_path):
    conn = sqlite3.connect(db_path)
    c = conn.cursor()
    c.execute('''
        CREATE TABLE IF NOT EXISTS predictions (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            message TEXT,
            label TEXT,
            probability REAL,
            created_at TEXT
        )
    ''')
    conn.commit()
    conn.close()

def insert_history(db_path, message, label, probability):
    conn = sqlite3.connect(db_path)
    c = conn.cursor()
    c.execute('''
        INSERT INTO predictions (message, label, probability, created_at)
        VALUES (?, ?, ?, ?)
    ''', (message, label, probability, datetime.utcnow().isoformat()))
    conn.commit()
    conn.close()

def get_history(db_path, limit=100):
    conn = sqlite3.connect(db_path)
    c = conn.cursor()
    c.execute('SELECT id, message, label, probability, created_at FROM predictions ORDER BY id DESC LIMIT ?', (limit,))
    rows = c.fetchall()
    conn.close()
    result = []
    for r in rows:
        result.append({
            "id": r[0],
            "message": r[1],
            "label": r[2],
            "probability": r[3],
            "created_at": r[4]
        })
    return result

def clear_history(db_path):
    conn = sqlite3.connect(db_path)
    c = conn.cursor()
    c.execute("DELETE FROM predictions")  # clears all rows in the predictions table
    conn.commit()
    conn.close()

