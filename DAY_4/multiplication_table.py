"""Print a multiplication table."""

try:
    number = int(input("Enter a positive integer: "))
except ValueError:
    print("Please enter a whole number.")
else:
    if number < 1:
        print("Number must be positive.")
    else:
        for multiplier in range(1, 11):
            print(f"{number} x {multiplier} = {number * multiplier}")
