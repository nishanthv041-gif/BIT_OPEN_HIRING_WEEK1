"""Calculate the sum of a user-selected count of numbers."""


def main():
    try:
        count = int(input("How many numbers: "))
    except ValueError:
        print("Please enter a valid whole number.")
        return
    if count <= 0:
        print("The count must be positive.")
        return

    numbers = []
    for index in range(1, count + 1):
        try:
            numbers.append(float(input(f"Enter number {index}: ")))
        except ValueError:
            print("Please enter valid numbers only.")
            return
    print(f"Sum: {sum(numbers):g}")


if __name__ == "__main__":
    main()

# Sample input: 3 / 4 / 5 / 6
# Sample output: Sum: 15
