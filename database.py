import sqlite3

def save_device(data):
    conn = sqlite3.connect("devices.db")
    cursor = conn.cursor()

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS devices(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        brand TEXT,
        model TEXT,
        condition TEXT,
        physical_score REAL,
        damage_score REAL,
        refurbish_value REAL,
        recommendation TEXT
    )
    """)

    cursor.execute("""
    INSERT INTO devices
    (brand, model, condition, physical_score, damage_score, refurbish_value, recommendation)
    VALUES (?,?,?,?,?,?,?)
    """, data)

    conn.commit()
    conn.close()