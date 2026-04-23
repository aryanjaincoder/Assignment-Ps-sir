# Demonstrating loop control statements

print("Demonstrating 'break' (stops at 5):")
for i in range(1, 10):
    if i == 5:
        break
    print(i, end=" ")

print("\n\nDemonstrating 'continue' (skips 5):")
for i in range(1, 10):
    if i == 5:
        continue
    print(i, end=" ")

print("\n\nDemonstrating 'pass' (does nothing, placeholder):")
for i in range(1, 6):
    if i == 3:
        pass  # Will be implemented later
    print(i, end=" ")
