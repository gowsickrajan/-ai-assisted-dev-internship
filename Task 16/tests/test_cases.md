# Identical Test Cases (`tests/test_cases.md`)

All test cases below are sent as identical standard input (`stdin`) lines to both `python/student_marks.py` and `javascript/student_marks.js`.

| # | Test Case Name | Student Name | Subject Marks / Raw Input | Expected Result |
|---|---|---|---|---|
| 1 | Passing marks | `Arun` | `80`, `75`, `90` | Total `245.00`, Average `81.67`, `PASS` (exit `0`) |
| 2 | Failing marks (one subject < 35) | `Ravi` | `30`, `70`, `80` | Total `180.00`, Average `60.00`, `FAIL` (exit `0`) |
| 3 | Minimum passing marks | `Meena` | `35`, `35`, `35` | Total `105.00`, Average `35.00`, `PASS` (exit `0`) |
| 4 | Zero marks | `Karthik` | `0`, `0`, `0` | Total `0.00`, Average `0.00`, `FAIL` (exit `0`) |
| 5 | Maximum marks | `Divya` | `100`, `100`, `100` | Total `300.00`, Average `100.00`, `PASS` (exit `0`) |
| 6 | Negative mark | `Arun` | `-1`, `50`, `60` | Reject `-1` (`Error: Marks for Subject 1 must be between 0 and 100.`, exit `1`) |
| 7 | Above maximum mark | `Arun` | `101`, `50`, `60` | Reject `101` (`Error: Marks for Subject 1 must be between 0 and 100.`, exit `1`) |
| 8 | Decimal marks | `Ananya` | `75.5`, `80.5`, `90.5` | Total `246.50`, Average `82.17`, `PASS` (exit `0`) |
| 9 | Invalid text input | `Arun` | `abc`, `50`, `60` | Reject `abc` (`Error: Invalid text input for Subject 1. Please enter a valid number.`, exit `1`) |
| 10 | Missing input (EOF before Subject 2) | `Arun` | `80` (EOF next) | Reject missing line (`Error: Missing input for Subject 2.`, exit `1`) |
| 11 | Blank mark line | `Arun` | `""`, `50`, `60` | Reject empty mark (`Error: Missing input for Subject 1. Please enter a mark between 0 and 100.`, exit `1`) |
| 12 | Empty student name | `"   "` | `80`, `75`, `90` | Reject blank name (`Error: Student name cannot be empty.`, exit `1`) |
| 13 | Decimal just below pass mark | `Deepa` | `34.99`, `90`, `95` | Total `219.99`, Average `73.33`, `FAIL` (exit `0`) |
| 14 | Mixed alphanumeric text | `Arun` | `80abc`, `50`, `60` | Reject `80abc` (`Error: Invalid text input for Subject 1. Please enter a valid number.`, exit `1`) |
