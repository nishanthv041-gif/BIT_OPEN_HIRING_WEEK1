"""Find the largest of three numbers."""


def read_number(prompt):
    while True:
        try:
            return float(input(prompt))
        except ValueError:
            print("Please enter a valid number.")


def main():
    numbers = [read_number(f"Enter number {index}: ") for index in range(1, 4)]
    print(f"The largest number is: {max(numbers):g}")


if __name__ == "__main__":
    main()

# Sample input: 8 / 21 / 14
# Sample output: The largest number is: 21
