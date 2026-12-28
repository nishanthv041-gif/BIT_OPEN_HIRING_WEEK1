"""Analyze a comma-separated list of numbers."""


def main():
    text = input("Enter numbers separated by commas: ")
    if not text.strip():
        print("Please enter at least one number.")
        return

    try:
        numbers = [float(item.strip()) for item in text.split(",")]
    except ValueError:
        print("Please enter only comma-separated numbers.")
        return

    print(f"Numbers: {numbers}")
    print(f"Count: {len(numbers)}")
    print(f"Sum: {sum(numbers):g}")
    print(f"Average: {sum(numbers) / len(numbers):g}")
    print(f"Maximum: {max(numbers):g}")
    print(f"Minimum: {min(numbers):g}")


if __name__ == "__main__":
    main()

# Sample input: 10,20,30,40
# Sample output: Count 4, sum 100, average 25, maximum 40, minimum 10
