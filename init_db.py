import sqlite3
connection = sqlite3.connect("portal.db")
cursor = connection.cursor()
cursor.execute("""
    CREATE TABLE IF NOT EXISTS bookings (
        id              INTEGER PRIMARY KEY AUTOINCREMENT,
        client_id       INTEGER NOT NULL,
        photographer_id TEXT,
        shoot_type      TEXT NOT NULL,
        shoot_date      TEXT NOT NULL,
        location        TEXT NOT NULL,
        message         TEXT,
        status          TEXT DEFAULT 'Pending',
        submitted_at    TEXT NOT NULL
    )
""")
connection.commit()
connection.close()
print("Database created successfully! portal.db is ready.")
