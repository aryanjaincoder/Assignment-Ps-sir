# Demonstrating seek()
with open("seek_demo.txt", "w+") as f:
    f.write("0123456789")
    f.seek(5) # Move pointer to 5th position
    print(f"Pointer at index 5 reads: {f.read(1)}")
    
    f.seek(0) # Move back to start
    print(f"Pointer at start reads: {f.read(3)}")
