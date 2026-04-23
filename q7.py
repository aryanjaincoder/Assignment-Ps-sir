# Iterating through different data structures

# 1. String
text = "Python"
print("Iterating through String:")
for char in text:
    print(char, end=" ")

# 2. List
fruits = ["Apple", "Banana", "Cherry"]
print("\n\nIterating through List:")
for fruit in fruits:
    print(fruit)

# 3. Dictionary
info = {"Name": "Neetendra", "Course": "BCA", "Year": "4th Sem"}
print("\nIterating through Dictionary (Key: Value):")
for key, value in info.items():
    print(f"{key}: {value}")
