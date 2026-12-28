"""Calculate 1 + 2 + ... + N using a loop."""

try:
    limit = int(input("Enter N: "))
except ValueError:
    print("Please enter a whole number.")
else:
    if limit < 1:
        print("N must be positive.")
    else:
        total = 0
        for number in range(1, limit + 1):
            total += number
        print(f"Sum: {total}")
