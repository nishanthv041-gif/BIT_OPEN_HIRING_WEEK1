"""Print numbers from 1 to N using a for loop."""

try:
    limit = int(input("Enter N: "))
except ValueError:
    print("Please enter a whole number.")
else:
    if limit < 1:
        print("N must be positive.")
    else:
        for number in range(1, limit + 1):
            print(number)
