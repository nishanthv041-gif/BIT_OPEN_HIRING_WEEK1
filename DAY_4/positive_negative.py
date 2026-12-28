"""Classify an integer as positive, negative or zero."""

try:
    number = int(input("Enter an integer: "))
except ValueError:
    print("Please enter a whole number.")
else:
    if number > 0:
        print("Positive")
    elif number < 0:
        print("Negative")
    else:
        print("Zero")
