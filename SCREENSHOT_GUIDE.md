# Screenshot Guide

Capture only real terminal output. Replace usernames or personal details only if they appear; do not edit screenshots to create fake results.

## Day 1

| Program | Command | Sample input | Expected output | Filename | Destination |
|---|---|---|---|---|---|
| baseline.py | `py -3.12 DAY_1\baseline.py` | verified name / age | title, name, age and Python | `day1_baseline.png` | `DAY_1\SCREENSHOT\` |
| logic_test.py | `py -3.12 DAY_1\logic_test.py` | `17` | Odd Number | `day1_logic_odd.png` | `DAY_1\SCREENSHOT\` |
| data_literacy.py | `py -3.12 DAY_1\data_literacy.py` | none | total 425, average 85.0, highest 95, lowest 75 | `day1_data_literacy.png` | `DAY_1\SCREENSHOT\` |

## Day 2

| Program | Command | Sample input | Expected output | Filename | Destination |
|---|---|---|---|---|---|
| environment_check.py | `py -3.12 DAY_2\environment_check.py` | none | Python/pip/executable and execution test | `day2_environment.png` | `DAY_2\SCREENSHOTS\` |
| programs | run each file with a sample in `DAY_5/test_results.md` | program-specific | matching output | `day2_<program>.png` | `DAY_2\SCREENSHOTS\` |
| Jupyter | open `DAY_2\jupyter_test.ipynb` in Jupyter/VS Code and run all | none | executed code and outputs | `day2_jupyter.png` | `DAY_2\SCREENSHOTS\` |

## Day 3

| Program | Command | Sample input | Expected output | Filename | Destination |
|---|---|---|---|---|---|
| variables.py | `py -3.12 DAY_3\variables.py` | none | student variable details | `day3_variables.png` | `DAY_3\SCREENSHOTS\` |
| data_types.py | `py -3.12 DAY_3\data_types.py` | none | eight type labels | `data_type.png` (actual existing filename) | `DAY_3\SCREENSHOTS\` |
| input_output.py | `py -3.12 DAY_3\input_output.py` | `Priya`, `20`, `Python` | formatted student details | `day3_input_output.png` | `DAY_3\SCREENSHOTS\` |
| arithmetic_operators.py | `py -3.12 DAY_3\arithmetic_operators.py` | `17`, `5` | seven arithmetic operations | `day3_arithmetic.png` | `DAY_3\SCREENSHOTS\` |
| type_conversion.py | `py -3.12 DAY_3\type_conversion.py` | none | conversions and handled invalid conversion | `day3_conversion.png` | `DAY_3\SCREENSHOTS\` |

## Day 4

| Program | Command | Sample input | Expected output | Filename | Destination |
|---|---|---|---|---|---|
| even_odd.py | `py -3.12 DAY_4\even_odd.py` | `17`, then `0` | Odd / Even | `day4_even_odd.png` | `DAY_4\SCREENSHOTS\` |
| positive_negative.py | `py -3.12 DAY_4\positive_negative.py` | `12`, `-4`, `0` in separate runs | Positive / Negative / Zero | `day4_positive_negative.png` | `DAY_4\SCREENSHOTS\` |
| largest_of_three.py | `py -3.12 DAY_4\largest_of_three.py` | `8`, `8`, `8` | Largest: 8 | `day4_largest.png` | `DAY_4\SCREENSHOTS\` |
| number_sequence.py | `py -3.12 DAY_4\number_sequence.py` | `5` | 1 to 5 | `day4_sequence.png` | `DAY_4\SCREENSHOTS\` |
| sum_of_numbers.py | `py -3.12 DAY_4\sum_of_numbers.py` | `5` | Sum: 15 | `day4_sum.png` | `DAY_4\SCREENSHOTS\` |
| optional programs | run each | normal and edge inputs | matching actual output | `day4_optional_<name>.png` | `DAY_4\SCREENSHOTS\` |

## Day 5

Capture Git status/log evidence manually:

| Activity | Command | Filename | Destination |
|---|---|---|---|
| Git status | `git status` | `day5_git_status.png` | `DAY_5\SCREENSHOTS\` |
| Commit log | `git log --oneline` | `day5_git_log.png` | `DAY_5\SCREENSHOTS\` |
| Remotes | `git remote -v` | `day5_git_remote.png` | `DAY_5\SCREENSHOTS\` |

## Already available screenshots

Preserve existing files across all screenshot folders. Do not rename or overwrite existing evidence unless intentionally organizing a copy.

Currently present:
- `DAY_1\SCREENSHOT\`: `baseline.png`, `data_literacy.png`, `logicaltest.png` (note: `logicaltest.png` shows Even input `12`; `day1_logic_odd.png` is optional if Odd input `17` is also needed)
- `DAY_2\SCREENSHOTS\`: `Screenshot 2026-12-28 174840.png` (Python/pip), `Screenshot 2026-12-28 174923.png` (Jupyter versions), `Screenshot 2026-12-28 175108.png` (Git version/log/status)
- `DAY_3\SCREENSHOTS\`: `variables.png`, `data_type.png`, `input_output.png`, `arithmetic_operators.png`, `type_conversion.png`
- `DAY_4\SCREENSHOTS\`: `even_odd.png`, `positive_negative.png`, `largest_of_three.png`, `number_sequence.png`, `sum_of_numbers.png`, `multiplication_table.png`, `factorial.png`, `prime_number.png`, `sum_of_digits.png`
- `DAY_5\SCREENSHOTS\`: `baseline_result.png`, `github_notes.png`, `test_results.png`, `git_final_commit.png` (`git log --oneline` and `git status` at commit `bdbdb42`)

Still missing if required by your evaluator:
- `DAY_2\SCREENSHOTS\day2_environment.png` (`environment_check.py`)
- `DAY_2\SCREENSHOTS\day2_jupyter.png` (executed `jupyter_test.ipynb`)
- `DAY_2\SCREENSHOTS\day2_<program>.png` (the 8 scripts under `DAY_2\programs\`)
- `DAY_5\SCREENSHOTS\day5_git_remote.png` (`git remote -v`, plus optional updated `day5_git_status.png` / `day5_git_log.png` after pushing to GitHub)
