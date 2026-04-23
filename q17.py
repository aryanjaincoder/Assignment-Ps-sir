# First, let's create a dummy file for reading
with open("test.txt", "w") as f:
    f.write("Line 1\nLine 2\nLine 3")

# File reading operations
with open("test.txt", "r") as file:
    print("Using read():")
    file.seek(0) # Go to start
    print(file.read())

    print("\nUsing readline():")
    file.seek(0)
    print(file.readline().strip())

    print("\nUsing readlines():")
    file.seek(0)
    print(file.readlines())
