# Dictionary operations
student = {"name": "Amit", "age": 20}

# Add
student["city"] = "Delhi"
print(f"After Adding: {student}")

# Update
student.update({"age": 21})
print(f"After Updating age: {student}")

# Delete
del student["name"]
print(f"After Deleting name: {student}")
