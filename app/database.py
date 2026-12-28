import sqlite3
from contextlib import closing

DB_PATH = "prices.db"

def get_conn():
    conn = sqlite3.connect(DB_PATH, timeout=10)
    conn.execute("PRAGMA journal_mode=WAL")
    return conn

def price_storage():
    with closing(get_conn()) as conn, conn:
        conn.execute("""
                    CREATE TABLE IF NOT EXISTS prices (
                id        INTEGER PRIMARY KEY AUTOINCREMENT,
                price     REAL NOT NULL,
                timestamp TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP
            )
        """)

def current_cash():
    with closing(get_conn()) as conn, conn:
        conn.execute("""
            CREATE TABLE IF NOT EXISTS cash (
                id   INTEGER PRIMARY KEY CHECK (id = 1),
                cash REAL NOT NULL CHECK (cash >= 0)
            )
        """)
        # Only inserts if the row doesn't exist, so restarts don't reset cash
        conn.execute("INSERT OR IGNORE INTO cash (id, cash) VALUES (1, 10000)")

def get_cash():
    with closing(get_conn()) as conn, conn:
        row = conn.execute("""
        Select cash From cash""").fetchone()
    return row[0] if row else None


def current_holding():
    with closing(get_conn()) as conn, conn:
        conn.execute("""
            CREATE TABLE IF NOT EXISTS holdings (
                symbol TEXT PRIMARY KEY,
                amount INTEGER NOT NULL DEFAULT 0 CHECK (amount >= 0)
            )
        """)

def trade_history():
    with closing(get_conn()) as conn, conn:
        conn.execute("""
            CREATE TABLE IF NOT EXISTS history (
                id        INTEGER PRIMARY KEY AUTOINCREMENT,
                symbol    TEXT NOT NULL,
                timestamp TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP,
                side      TEXT NOT NULL CHECK (side IN ('buy', 'sell')),
                price     REAL NOT NULL,
                amount    INTEGER NOT NULL CHECK (amount > 0)
            )
        """)


def insert_price(price):
    with closing(get_conn()) as conn, conn:
        conn.execute("INSERT INTO prices (price) VALUES (?)", (price,))

def get_price():
    with closing(get_conn()) as conn:
        row = conn.execute(
            "SELECT price FROM prices ORDER BY id DESC LIMIT 1"
        ).fetchone()
    return row[0] if row else None


# Initialize database
if __name__ == "__main__":
    price_storage()
    current_cash()
    current_holding()
    trade_history()
    print("Database created!")
