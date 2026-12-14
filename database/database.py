
import sqlite3
from pathlib import Path

DB_PATH = Path(__file__).resolve().parent / "finance.db"

def get_connection(db_path=DB_PATH):
    return sqlite3.connect(db_path)

def initialize_database(db_path=DB_PATH):
    with get_connection(db_path) as conn:
        conn.execute("""
            CREATE TABLE IF NOT EXISTS transactions (
                id TEXT PRIMARY KEY,
                amount REAL NOT NULL,
                invoice_amount REAL NOT NULL
            )
        """)
