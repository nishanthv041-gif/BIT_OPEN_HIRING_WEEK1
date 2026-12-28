# Day 4 - Conditional Statements and Loops

## Objectives

- Use `if`, `elif`, and `else`.
- Use comparison and logical operators.
- Repeat actions with `for` and `while` loops.
- Use `range()` in loops.
- Apply conditions and loops to simple problems.

## Concepts

### if, elif and else

An `if` statement runs code when a condition is true. `elif` checks another condition, and `else` runs when earlier conditions are false.

### Comparison operators

Common operators are `==`, `!=`, `<`, `<=`, `>`, and `>=`.

### Logical operators

`and`, `or`, and `not` combine or invert conditions.

### for loop

A `for` loop repeats for each item in a sequence or a range.

### while loop

A `while` loop repeats while a condition remains true. The condition must eventually change to avoid an infinite loop.

### range()

`range(stop)` produces values from 0 to stop minus 1. `range(start, stop)` is useful for sequences such as 1 to N.

## Program explanations

- `even_odd.py`: uses modulus `%` to test divisibility by 2.
- `positive_negative.py`: compares a number with zero.
- `largest_of_three.py`: compares three values and prints the maximum.
- `number_sequence.py`: prints `1` through `N` with `range`.
- `sum_of_numbers.py`: adds values in a `for` loop.
- `multiplication_table.py`, `factorial.py`, `prime_number.py`, and `sum_of_digits.py`: optional loop and condition practice.

## Actual test results

These programs and edge cases were executed with Python 3.12.10:

| Program | Input(s) | Result |
|---|---|---|
| even_odd.py | 17 | Odd |
| even_odd.py | 0 | Even |
| positive_negative.py | 12, -4, 0 | Positive, Negative, Zero |
| largest_of_three.py | 8, 8, 8 | 8 |
| number_sequence.py | 5 | 1, 2, 3, 4, 5 |
| sum_of_numbers.py | 5 | 15 |
| multiplication_table.py | 7 | 7 x 1 through 7 x 10 |
| factorial.py | 5 and 0 | 120 and 1 |
| prime_number.py | 29 and 30 | Prime and Not prime |
| sum_of_digits.py | 1234 | 10 |

## Learning outcomes

- I can choose actions using conditions.
- I can classify numbers and handle equal or edge-case values.
- I can repeat calculations with loops.
- I can explain normal, zero, negative and invalid inputs.

## Manual screenshot commands

Run from the project root and enter the stated sample input:

```powershell
py -3.12 DAY_4\even_odd.py
py -3.12 DAY_4\positive_negative.py
py -3.12 DAY_4\largest_of_three.py
py -3.12 DAY_4\number_sequence.py
py -3.12 DAY_4\sum_of_numbers.py
py -3.12 DAY_4\multiplication_table.py
py -3.12 DAY_4\factorial.py
py -3.12 DAY_4\prime_number.py
py -3.12 DAY_4\sum_of_digits.py
```
