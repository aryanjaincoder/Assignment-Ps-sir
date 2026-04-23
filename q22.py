import sqlite3

conn = sqlite3.connect("my_database.db")
cursor = conn.cursor()

# INSERT
cursor.execute("INSERT INTO students (name, grade) VALUES ('Neetendra', 'A')")

# SELECT
cursor.execute("SELECT * FROM students")
print("Select Result:", cursor.fetchall())

# UPDATE
cursor.execute("UPDATE students SET grade = 'A+' WHERE name = 'Neetendra'")

# DELETE
# cursor.execute("DELETE FROM students WHERE name = 'Neetendra'")

conn.commit()
conn.close()
print("CRUD operations completed.")
