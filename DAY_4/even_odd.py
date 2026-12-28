"""Check whether an integer is even or odd."""

try:
    number = int(input("Enter an integer: "))
except ValueError:
    print("Please enter a whole number.")
else:
    print("Even" if number % 2 == 0 else "Odd")
