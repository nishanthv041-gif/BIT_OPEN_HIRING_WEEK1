# Week 1 Test Results

This record contains only results from actual final-audit executions. PASS means the program or notebook executed and its checked output was correct. It does not claim official college challenge approval.

## Python programs

| Program | Test input | Expected/checked output | Actual output | Status |
|---|---|---|---|---|
| DAY_1/baseline.py | verified temporary name / 20 | student name and age printed | name and age printed; temporary audit name was used | PASS |
| DAY_1/logic_test.py | 17 | Odd Number | Odd Number | PASS |
| DAY_1/data_literacy.py | none | 425, 85.0, 95, 75 | 425, 85.0, 95, 75 | PASS |
| DAY_2/environment_check.py | none | Python/pip/executable details and arithmetic test | Python 3.12.10, pip 25.0.1, executable and 10 + 5 = 15 | PASS |
| DAY_2/programs/student_details.py | Priya / 20 / Python | formatted details | formatted details | PASS |
| DAY_2/programs/arithmetic_operations.py | 12 / 4 | 16, 8, 48, 3 | 16, 8, 48, 3 | PASS |
| DAY_2/programs/even_odd.py | 17 | 17 is odd | 17 is odd | PASS |
| DAY_2/programs/largest_number.py | 8 / 21 / 14 | 21 | 21 | PASS |
| DAY_2/programs/multiplication_table.py | 7 | 7 times table through 70 | 7 times table through 70 | PASS |
| DAY_2/programs/sum_of_numbers.py | 3 / 4 / 5 / 6 | 15 | 15 | PASS |
| DAY_2/programs/list_analysis.py | 10,20,30,40 | count 4, sum 100, average 25, max 40, min 10 | same values | PASS |
| DAY_2/programs/simple_calculator.py | 18 / * / 3 | 54 | 54 | PASS |
| DAY_3/variables.py | none | student variables printed | name, age, course and attendance printed | PASS |
| DAY_3/data_types.py | none | eight requested types displayed | int, float, str, bool, list, tuple, set and dict displayed | PASS |
| DAY_3/input_output.py | Priya / 20 / Python | formatted details | formatted details | PASS |
| DAY_3/arithmetic_operators.py | 17 / 5 | all seven operations | 22, 12, 85, 3.4, 2, 3, 17^5 shown in scientific format | PASS |
| DAY_3/arithmetic_operators.py | 17 / 0 | division/modulus/floor division safely handled | undefined messages; exponentiation 1 | PASS |
| DAY_3/type_conversion.py | none | conversions and invalid conversion handling | conversions and handled ValueError | PASS |
| DAY_4/even_odd.py | 17 / 0 | Odd / Even | Odd / Even | PASS |
| DAY_4/positive_negative.py | 12 / -4 / 0 | Positive / Negative / Zero | Positive / Negative / Zero | PASS |
| DAY_4/largest_of_three.py | 8 / 8 / 8 | 8 | 8 | PASS |
| DAY_4/number_sequence.py | 5 | 1 through 5 | 1 through 5 | PASS |
| DAY_4/sum_of_numbers.py | 5 | 15 | 15 | PASS |
| DAY_4/multiplication_table.py | 7 | 7 times table through 70 | 7 times table through 70 | PASS |
| DAY_4/factorial.py | 5 / 0 | 120 / 1 | 120 / 1 | PASS |
| DAY_4/prime_number.py | 29 / 30 | Prime / Not prime | Prime / Not prime | PASS |
| DAY_4/sum_of_digits.py | 1234 | 10 | 10 | PASS |
| DAY_4/sum_of_digits.py | -1 | clear invalid-input message | clear invalid-input message | PASS |

## Syntax and notebook

| Check | Result | Status |
|---|---|---|
| compileall for DAY_1, DAY_2/programs, DAY_3 and DAY_4 | completed with no syntax errors | PASS |
| DAY_2/jupyter_test.ipynb | `jupyter nbconvert --execute --to notebook --inplace` completed; 10 code cells, 10 with execution counts | PASS |

## Failed tests

No tested program failed in the final audit. One-time tool-command formatting errors during prior audits are not project program failures.
