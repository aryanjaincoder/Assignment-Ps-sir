# Program to print multiplication table
num = int(input("Enter the number for the table: "))

print(f"Multiplication Table of {num}:")
for i in range(1, 11):
    print(f"{num} x {i} = {num * i}")
