"""Check whether an integer is even or odd."""


def main():
    try:
        number = int(input("Enter an integer: "))
    except ValueError:
        print("Please enter a valid whole number.")
        return

    result = "even" if number % 2 == 0 else "odd"
    print(f"{number} is {result}.")


if __name__ == "__main__":
    main()

# Sample input: 17
# Sample output: 17 is odd.
