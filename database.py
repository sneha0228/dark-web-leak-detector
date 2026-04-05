import sqlite3

def init_db():
    conn = sqlite3.connect("leaks.db")
    cursor = conn.cursor()

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS alerts (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        message TEXT
    )
    """)

    conn.commit()
    conn.close()

def save_alert(alert):
    conn = sqlite3.connect("leaks.db")
    cursor = conn.cursor()

    cursor.execute("INSERT INTO alerts (message) VALUES (?)", (alert,))
    
    conn.commit()
    conn.close()

def fetch_alerts():
    conn = sqlite3.connect("leaks.db")
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM alerts ORDER BY id DESC")
    data = cursor.fetchall()

    conn.close()
    return data