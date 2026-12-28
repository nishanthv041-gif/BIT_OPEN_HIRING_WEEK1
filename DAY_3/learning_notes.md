# Day 3 - Python Fundamentals

## Objectives

- Store and reuse values with variables.
- Recognize common Python data types.
- Read user input and display output.
- Use arithmetic operators.
- Convert values between Python types.

## Concepts and program explanations

### variables.py

Variables are named locations used to store values. The program stores a student name, age, course, and attendance percentage, then prints them.

### data_types.py

The program demonstrates `int`, `float`, `str`, `bool`, `list`, `tuple`, `set`, and `dict`, and uses `type()` to display each value's Python type.

### input_output.py

`input()` reads text from the terminal. The program validates age as a positive whole number and checks that name and course are not empty.

### arithmetic_operators.py

The program demonstrates `+`, `-`, `*`, `/`, `%`, `//`, and `**`. Division-based operations are protected when the second number is zero.

### type_conversion.py

The program demonstrates `str()`, `int()`, `float()`, `bool()`, `list()`, `tuple()`, and `set()`. It also demonstrates handling an invalid `int()` conversion with `try` and `except`.

## Actual verification results

The following checks were executed successfully with Python 3.12:

| Check | Actual result |
|---|---|
| Syntax compilation for DAY_3 | Passed; `py -3.12 -m compileall -q DAY_3` completed without errors |
| variables.py | Printed name, age, course, and attendance successfully |
| data_types.py | Printed all eight requested data types successfully |
| input_output.py | Sample input Priya / 20 / Python produced the expected details |
| arithmetic_operators.py | Sample input 17 / 5 produced 22, 12, 85, 3.4, 2, 3, and 1.41986e+06 |
| type_conversion.py | Common conversions ran successfully and invalid conversion was handled |

No screenshots were generated or claimed. The `DAY_3\SCREENSHOTS` path is an actual directory.

## Learning outcomes

- I can create and use variables.
- I can identify common built-in Python types.
- I can read, validate, and display terminal input.
- I can perform arithmetic operations and handle division by zero.
- I can perform type conversions and handle a conversion error.

## Terminal commands for manual screenshots

Run these from the project root:

```powershell
cd C:\Users\rpnis\OneDrive\Desktop\BIT_OPEN_HIRING_WEEK1
py -3.12 -m compileall -q DAY_3
py -3.12 DAY_3\variables.py
py -3.12 DAY_3\data_types.py
py -3.12 DAY_3\input_output.py
py -3.12 DAY_3\arithmetic_operators.py
py -3.12 DAY_3\type_conversion.py
```

### Required interactive sample inputs

For `input_output.py`, enter:

```text
Priya
20
Python
```

For `arithmetic_operators.py`, enter:

```text
17
5
```

Optional invalid-input checks:

- In `input_output.py`, enter `-2` for age to verify the positive-age message.
- In `arithmetic_operators.py`, enter `17` and `0` to verify zero-division handling.

Capture screenshots manually if required; do not use edited or generated fake evidence.
