"""Demonstrate common Python type conversions."""

# str() converts a value to text.
age_text = str(20)
print("20 converted to text:", age_text, type(age_text).__name__)

# int() converts a whole-number string to an integer.
count = int("12")
print('"12" converted to int:', count, type(count).__name__)

# float() converts numeric text to a floating-point number.
price = float("99.50")
print('"99.50" converted to float:', price, type(price).__name__)

# bool() converts a value to True or False.
print("bool(1):", bool(1), type(bool(1)).__name__)
print("bool(0):", bool(0), type(bool(0)).__name__)

# list(), tuple(), and set() convert compatible sequences.
text = "Python"
print("String to list:", list(text))
print("List to tuple:", tuple(["Git", "Python"]))
print("List to set:", set(["Python", "Git", "Python"]))

# Conversion errors can occur; handle them clearly.
try:
    int("not a number")
except ValueError:
    print("int('not a number') caused ValueError; invalid text cannot be converted.")
