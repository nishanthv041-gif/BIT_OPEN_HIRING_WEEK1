"""Calculate a number's factorial using a loop."""

try:
    number = int(input("Enter a non-negative integer: "))
except ValueError:
    print("Please enter a whole number.")
else:
    if number < 0:
        print("Factorial is not defined for negative integers.")
    else:
        factorial = 1
        for value in range(1, number + 1):
            factorial *= value
        print(f"Factorial: {factorial}")
