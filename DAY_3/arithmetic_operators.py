"""Demonstrate Python arithmetic operators."""


def read_number(prompt):
    """Read a number and repeat until valid input is entered."""
    while True:
        try:
            return float(input(prompt))
        except ValueError:
            print("Please enter a valid number.")


first = read_number("Enter first number: ")
second = read_number("Enter second number: ")

print(f"Addition (+): {first:g} + {second:g} = {first + second:g}")
print(f"Subtraction (-): {first:g} - {second:g} = {first - second:g}")
print(f"Multiplication (*): {first:g} * {second:g} = {first * second:g}")
if second == 0:
    print("Division (/): undefined when the second number is zero.")
    print("Modulus (%): undefined when the second number is zero.")
    print("Floor division (//): undefined when the second number is zero.")
else:
    print(f"Division (/): {first:g} / {second:g} = {first / second:g}")
    print(f"Modulus (%): {first:g} % {second:g} = {first % second:g}")
    print(f"Floor division (//): {first:g} // {second:g} = {first // second:g}")
print(f"Exponentiation (**): {first:g} ** {second:g} = {first ** second:g}")
