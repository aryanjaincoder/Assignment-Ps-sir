import sqlite3

# Connecting to database (creates file if not exists)
conn = sqlite3.connect("my_database.db")
cursor = conn.cursor()

# Creating a table
cursor.execute("""
CREATE TABLE IF NOT EXISTS students (
    id INTEGER PRIMARY KEY,
    name TEXT,
    grade TEXT
)
""")
print("Database connected and table created.")
conn.close()
