"""Print a multiplication table for a positive integer."""


def main():
    try:
        number = int(input("Enter a positive integer: "))
    except ValueError:
        print("Please enter a valid whole number.")
        return
    if number <= 0:
        print("Please enter a positive integer.")
        return

    for multiplier in range(1, 11):
        print(f"{number} x {multiplier} = {number * multiplier}")


if __name__ == "__main__":
    main()

# Sample input: 7
# Sample output: 7 x 1 = 7 through 7 x 10 = 70
