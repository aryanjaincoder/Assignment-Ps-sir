# Program to demonstrate variable assignment and swapping

# Variable Assignment
a = 5
b = 10

print(f"Before Swapping: a = {a}, b = {b}")

# Swapping using Python's shorthand
a, b = b, a

print(f"After Swapping: a = {a}, b = {b}")

# Swapping using a temporary variable
temp = a
a = b
b = temp

print(f"Swapping back using temp: a = {a}, b = {b}")
