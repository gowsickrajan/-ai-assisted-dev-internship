Converted a working Python student marks calculator into JavaScript and tested both versions using identical inputs.

# Task 16: Convert Code Between Languages

## 1. Project Overview

This project implements a beginner-friendly **Student Marks Calculator** in **Python**, converts it cleanly into idiomatic **JavaScript (Node.js)**, and verifies both versions side by side using an automated comparison test runner with identical test inputs.

---

## 2. Features

- Accepts a student name and three subject marks (supports whole numbers and decimals).
- Rejects empty student names, blank mark lines, missing inputs (EOF), invalid text (such as `abc` or `80abc`), negative marks, and marks above `100`.
- Calculates total marks and average marks formatted consistently to two decimal places.
- Evaluates `PASS` only when **every** subject mark is at least `35`; otherwise outputs `FAIL`.
- Includes an automated cross-language test harness (`tests/compare_results.py`) verifying identical behavior across 14 test cases.

---

## 3. Folder Structure

```text
Task 16/
├── python/
│   └── student_marks.py
├── javascript/
│   └── student_marks.js
├── tests/
│   ├── test_cases.md
│   └── compare_results.py
├── README.md
├── BEHAVIOUR_DIFFERENCES.md
├── CONVERSION_NOTES.md
├── TEST_REPORT.md
└── .gitignore
```

---

## 4. Requirements

- **External packages:** None (`0` third-party libraries required).
- **Python installation requirements:** Python 3.10+ (verified on `Python 3.13.1`; uses standard library modules `math`, `sys`, `subprocess`, `dataclasses`, `pathlib`).
- **Node.js requirements:** Node.js 18+ (verified on `Node.js v24.11.1`; uses built-in `node:readline`).

Check installed versions in Windows PowerShell:

```powershell
python --version
node --version
```

---

## 5. How to Run (Windows PowerShell)

Navigate to the project directory:

```powershell
cd "E:\ai\Task 16"
```

### Run the Python Program

Interactive mode:

```powershell
python "python\student_marks.py"
```

Piped sample run (without generating `__pycache__`):

```powershell
"Arun`n80`n75`n90" | python -B "python\student_marks.py"
```

### Run the JavaScript Program

Interactive mode:

```powershell
node "javascript\student_marks.js"
```

Piped sample run:

```powershell
"Arun`n80`n75`n90" | node "javascript\student_marks.js"
```

### Run Automated Comparison Tests

```powershell
python -B "tests\compare_results.py"
```

---

## 6. Actual Test Results

Executing `python -B "tests\compare_results.py"` ran **14** identical test cases against both `python/student_marks.py` and `javascript/student_marks.js`:

- **Tests executed:** `14`
- **Passed:** `14`
- **Failed:** `0`

Covered scenarios:
- Passing (`80, 75, 90` -> Total `245.00`, Avg `81.67`, `PASS`)
- Failing with high average (`30, 70, 80` -> Total `180.00`, Avg `60.00`, `FAIL`)
- Boundary values (`35, 35, 35` -> `PASS`; `0, 0, 0` -> `FAIL`; `100, 100, 100` -> `PASS`; `34.99, 90, 95` -> `FAIL`)
- Decimals (`75.5, 80.5, 90.5` -> Total `246.50`, Avg `82.17`, `PASS`)
- Range errors (`-1, 50, 60` and `101, 50, 60` -> exit `1`)
- Invalid text (`abc`, `80abc` -> exit `1`), blank mark (`""` -> exit `1`), empty name (`"   "` -> exit `1`), and premature EOF (missing Subject 2 -> exit `1`)

See [`TEST_REPORT.md`](TEST_REPORT.md) and [`tests/test_cases.md`](tests/test_cases.md) for full details.

---

## 7. Behaviour Differences

Across all 14 executed test cases, **no unintended behaviour differences were observed** between the final verified Python and JavaScript programs (both produced identical exit codes and identical normalized outputs).

See [`BEHAVIOUR_DIFFERENCES.md`](BEHAVIOUR_DIFFERENCES.md) for the complete 14-row comparison table and explanations of the defensive alignment choices (such as guarding against JS `Number("") === 0`, JS `parseFloat("80abc") === 80`, Python `float("5_0") === 50.0`, default float formatting `245.0` vs `245`, and Windows `\r\n` vs `\n` line endings).

---

## 8. Conversion Notes

Key differences handled while converting Python to Node.js JavaScript are documented in [`CONVERSION_NOTES.md`](CONVERSION_NOTES.md), including:

- Syntax and naming conventions (`def`/indentation/`snake_case` vs `function`/`{}`/`camelCase`).
- Synchronous `input()` + `EOFError` vs asynchronous `node:readline` buffered line reading.
- Strict string-to-number validation so JavaScript does not coerce empty strings to `0` or accept trailing characters.
- Array reductions (`sum` / `all` vs `.reduce` / `.every`) and consistent `.2f` / `.toFixed(2)` formatting.

---

## 9. What I Learned

- Safe language conversion requires matching **data validation and edge-case semantics**, not just translating syntax.
- JavaScript's permissive `Number("")` (`0`) and `parseFloat("80abc")` (`80`) behave very differently from Python's strict `float()` unless explicitly guarded.
- Buffered async input handling in Node.js `readline` ensures piped test streams work just as reliably as interactive terminal typing.
- Cross-language subprocess comparison testing provides objective proof that two implementations behave identically.

---

Screenshots not included.
