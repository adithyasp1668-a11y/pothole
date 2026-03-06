import sqlite3

def init_db():
    conn = sqlite3.connect("hazards.db")
    c = conn.cursor()

    c.execute("""
        CREATE TABLE IF NOT EXISTS hazards (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            latitude REAL,
            longitude REAL,
            confidence REAL
        )
    """)

    conn.commit()
    conn.close()
