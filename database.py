import sqlite3


conn = sqlite3.connect("users.db")

cursor = conn.cursor()


cursor.execute("""
CREATE TABLE IF NOT EXISTS users (

    username TEXT,
    password TEXT,
    profile_pic TEXT
)
""")


conn.commit()

conn.close()

print("Database ready")