# List slicing and manipulation
my_list = [10, 20, 30, 40, 50, 60]

# Slicing
print(f"Original List: {my_list}")
print(f"Slicing (2 to 5): {my_list[2:5]}")

# Manipulation
my_list.append(70) # Add at end
my_list.insert(1, 15) # Add at index 1
my_list.remove(40) # Remove value 40
my_list[0] = 5 # Update value

print(f"Updated List: {my_list}")