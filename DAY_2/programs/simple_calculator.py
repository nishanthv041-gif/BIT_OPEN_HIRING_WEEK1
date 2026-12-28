"""Simple calculator supporting +, -, *, and /."""


def read_number(prompt):
    while True:
        try:
            return float(input(prompt))
        except ValueError:
            print("Please enter a valid number.")


def main():
    first = read_number("Enter first number: ")
    operation = input("Enter operation (+, -, *, /): ").strip()
    second = read_number("Enter second number: ")

    if operation == "+":
        result = first + second
    elif operation == "-":
        result = first - second
    elif operation == "*":
        result = first * second
    elif operation == "/":
        if second == 0:
            print("Division by zero is not allowed.")
            return
        result = first / second
    else:
        print("Invalid operation. Choose +, -, *, or /.")
        return
    print(f"Result: {result:g}")


if __name__ == "__main__":
    main()

# Sample input: 18 / * / 3
# Sample output: Result: 54
