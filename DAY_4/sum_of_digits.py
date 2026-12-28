"""Calculate the sum of digits in a non-negative integer."""

text = input("Enter a non-negative integer: ").strip()
if not text.isdigit():
    print("Please enter a valid non-negative whole number.")
else:
    digit_sum = sum(int(digit) for digit in text)
    print(f"Sum of digits: {digit_sum}")
