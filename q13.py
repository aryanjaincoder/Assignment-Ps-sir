# Tuple operations and immutability
my_tuple = (1, 2, 3, 4, 5)

print(f"Tuple: {my_tuple}")
print(f"Element at index 2: {my_tuple[2]}")

# Demonstrating Immutability
print("\nTrying to change tuple element (this will cause an error):")
try:
    my_tuple[0] = 10
except TypeError as e:
    print(f"Error caught: {e}")