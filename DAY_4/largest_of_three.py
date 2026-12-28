"""Find the largest of three numbers."""


def read_number(prompt):
    while True:
        try:
            return float(input(prompt))
        except ValueError:
            print("Please enter a valid number.")


first = read_number("Enter first number: ")
second = read_number("Enter second number: ")
third = read_number("Enter third number: ")

largest = max(first, second, third)
print(f"Largest: {largest:g}")
