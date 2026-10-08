import sqlite3
from pathlib import Path

SCHEMA = """
CREATE TABLE IF NOT EXISTS analyses (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    dataset_name TEXT NOT NULL,
    dataset_hash TEXT NOT NULL,
    analyzed_at TEXT NOT NULL,
    reel_count INTEGER NOT NULL,
    average_views REAL,
    average_engagement REAL,
    top_reel TEXT,
    average_score REAL
)
"""

def connect(path="reelscope.db"):
    Path(path).parent.mkdir(parents=True, exist_ok=True)
    con = sqlite3.connect(path)
    con.execute(SCHEMA)
    con.commit()
    return con
