# Write mode (Overwrites existing content)
with open("demo.txt", "w") as f:
    f.write("This is the initial content.\n")
    print("Data written successfully.")

# Append mode (Adds to existing content)
with open("demo.txt", "a") as f:
    f.write("This is appended content.\n")
    print("Data appended successfully.")
