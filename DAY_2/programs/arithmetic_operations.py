"""Perform the four basic arithmetic operations."""


def read_number(prompt):
    while True:
        try:
            return float(input(prompt))
        except ValueError:
            print("Please enter a valid number.")


def main():
    first = read_number("Enter first number: ")
    second = read_number("Enter second number: ")
    print(f"Addition: {first + second:g}")
    print(f"Subtraction: {first - second:g}")
    print(f"Multiplication: {first * second:g}")
    if second == 0:
        print("Division: Not possible (division by zero)")
    else:
        print(f"Division: {first / second:g}")


if __name__ == "__main__":
    main()

# Sample input: 12 / 4
# Sample output: Addition 16, subtraction 8, multiplication 48, division 3
