import sqlite3

DB_PATH = "app_prices.db"

def init_db():
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS pending_prices (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            item_name TEXT NOT NULL,
            price INTEGER NOT NULL,
            status TEXT DEFAULT 'pending',
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    """)
    conn.commit()
    conn.close()

def add_pending_price(item_name: str, price: int):
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    cursor.execute("INSERT INTO pending_prices (item_name, price) VALUES (?, ?)", (item_name, price))
    conn.commit()
    conn.close()

def get_pending_prices():
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    cursor.execute("SELECT id, item_name, price FROM pending_prices WHERE status = 'pending'")
    rows = cursor.fetchall()
    conn.close()
    return rows

def approve_price(price_id: int):
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    cursor.execute("UPDATE pending_prices SET status = 'approved' WHERE id = ?", (price_id,))
    conn.commit()
    conn.close()
