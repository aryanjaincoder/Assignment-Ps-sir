# Program to classify a number using nested if

number = float(input("Enter a number: "))

if number >= 0:
    if number == 0:
        print("The number is Zero.")
    else:
        print("The number is Positive.")
else:
    print("The number is Negative.")
