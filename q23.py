import sqlite3

conn = sqlite3.connect("my_database.db")
try:
    cursor = conn.cursor()
    cursor.execute("INSERT INTO students (name, grade) VALUES ('Test User', 'B')")
    
    # Intentionally causing an error to demonstrate rollback
    # cursor.execute("INSERT INTO non_existing_table VALUES (1)") 
    
    conn.commit() # Save changes
    print("Transaction Committed.")
except Exception as e:
    conn.rollback() # Undo changes if error occurs
    print(f"Transaction Rolled Back due to: {e}")
finally:
    conn.close()
