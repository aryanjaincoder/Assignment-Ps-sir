# Functions for string and list operations
def string_ops(s):
    print(f"Original String: {s}")
    print(f"Uppercase: {s.upper()}")
    print(f"Word List: {s.split()}")

def list_ops(l):
    print(f"Original List: {l}")
    l.sort()
    print(f"Sorted List: {l}")
    print(f"Sum of List: {sum(l)}")

# Calling functions
text = "python programming is fun"
numbers = [45, 12, 89, 7]

string_ops(text)
list_ops(numbers)

