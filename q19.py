# Copying file contents
try:
    with open("demo.txt", "r") as source:
        content = source.read()
    
    with open("copy_demo.txt", "w") as destination:
        destination.write(content)
    
    print("File copied successfully.")
except FileNotFoundError:
    print("Source file not found.")
