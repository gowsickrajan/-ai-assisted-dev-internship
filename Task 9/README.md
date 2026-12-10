# Student Term Report & Scholarship Calculator (`Task 9`)

**Internship:** Training Trains – AI-Assisted Development Internship  
**Task:** Task 9 – Documentation with AI

A self-contained Python 3 command-line application that collects student marks (`Math`, `Science`, `English`) and attendance percentages, validates all inputs, calculates totals, averages, letter grades, pass/fail status, and scholarship eligibility, and prints per-student and class summary reports.

---

## Features

- **Validated interactive input:** Re-prompts on empty student names, non-integer inputs, or out-of-range marks/attendance (`0–100`) and student count (`1–10`).
- **Automatic grading:** Computes total (`/300`), average, and letter grade (`A` >= 90, `B` >= 75, `C` >= 60, `D` >= 35, `F` < 35).
- **Strict pass/fail rules:** Marks `PASS` only when **every** subject is `>= 35` **and** attendance is `>= 75%`.
- **Scholarship check:** Marks `ELIGIBLE` when `PASS`, average `>= 85`, and attendance `>= 90%`.
- **Class summary:** Displays total students, pass/fail counts, scholarship count, class average, and top performer.
- **Zero external runtime dependencies:** `clean_code.py` runs using only the Python standard library; `pytest` is used solely for running tests.

---

## Technologies Used

- **Python 3** (standard library only for the application)
- **pytest** (unit and end-to-end test framework)
- **Python `venv`** (isolated virtual environment)

---

## Project Folder Structure

```text
Task 9/
├── README.md                  # Project overview, setup guide, and usage (this file)
├── API.md                     # Function-level API documentation for clean_code.py
├── DOCUMENTATION_REVIEW.md    # Accuracy audit comparing docs against source code
├── SETUP_TEST_REPORT.md       # Fresh virtual environment setup & verification results
└── project/
    ├── clean_code.py          # Main application with Google-style docstrings
    ├── requirements.txt       # Test dependency (pytest)
    └── tests/
        └── test_clean_code.py # 15 automated unit and CLI tests
```

---

## Prerequisites

- **Python 3.9+** (uses `list[int]` / `tuple[int, float]` type hints; verified on Python `3.13.1`)
- **`pip`** (included with standard Python installations)

---

## Installation & Virtual Environment Setup

Navigate into `Task 9/project` first:

```powershell
cd "Task 9/project"
```

### Windows (PowerShell / Command Prompt)

```powershell
python -m venv .venv
.venv\Scripts\activate
python -m pip install --upgrade pip
pip install -r requirements.txt
```

*(Note: If PowerShell execution policy blocks `.venv\Scripts\activate`, run `.venv\Scripts\Activate.ps1` after setting `Set-ExecutionPolicy -Scope CurrentUser RemoteSigned`, or invoke `.venv\Scripts\python.exe` directly.)*

### macOS / Linux

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
pip install -r requirements.txt
```

*(Note: `clean_code.py` itself uses only the Python standard library, so `requirements.txt` installs only `pytest` for running the test suite.)*

---

## How to Run the Program

From inside `Task 9/project` (with the virtual environment activated):

```powershell
python clean_code.py
```

---

## How to Run Tests

From inside `Task 9/project` (with the virtual environment activated):

```powershell
python -m pytest -v
```

---

## Sample Input and Actual Output

When running `python clean_code.py` with 2 students (`Ananya`: `90`, `92`, `88`, attendance `95`; `Ravi`: `80`, `30`, `70`, attendance `85`):

```text
=== Student Term Report System ===
Enter number of students (1-10): 2

--- Student 1 ---
Enter student name: Ananya
Enter Math marks (0-100): 90
Enter Science marks (0-100): 92
Enter English marks (0-100): 88
Enter attendance percentage (0-100): 95
Report for Ananya:
  Total: 270/300
  Average: 90.00
  Grade: A
  Attendance: 95%
  Status: PASS
  Scholarship: ELIGIBLE

--- Student 2 ---
Enter student name: Ravi
Enter Math marks (0-100): 80
Enter Science marks (0-100): 30
Enter English marks (0-100): 70
Enter attendance percentage (0-100): 85
Report for Ravi:
  Total: 180/300
  Average: 60.00
  Grade: C
  Attendance: 85%
  Status: FAIL
  Scholarship: NOT ELIGIBLE

=== Class Summary ===
Total Students: 2
Passed: 1
Failed: 1
Scholarship Eligible: 1
Class Average: 75.00
Top Performer: Ananya (90.00)
```

---

## Common Errors and Solutions

| Error / Issue | Cause | Solution |
|---|---|---|
| `Invalid input. Enter a whole number.` | Text or decimal (e.g., `85.5`) entered for marks, attendance, or student count | Enter a whole number (integer) only. |
| `Marks must be between 0 and 100.` | Mark `< 0` or `> 100` entered | Enter an integer from `0` to `100` inclusive. |
| `Please enter a number between 1 and 10.` | Student count `< 1` or `> 10` entered | Enter a number from `1` to `10`. |
| `Name cannot be empty.` | Blank input or only spaces entered for student name | Type a non-empty student name. |
| `No module named pytest` | `pytest` not installed in active environment | Activate `.venv` and run `pip install -r requirements.txt`. |
| PowerShell blocks `Activate.ps1` | Windows script execution policy is restricted | Run `Set-ExecutionPolicy -Scope CurrentUser RemoteSigned` or use `.venv\Scripts\python.exe`. |

---

## Learning Outcomes

- Learned how to write consistent **Google-style Python docstrings** (`Args`, `Returns`, `Raises`, `Example`) directly matching actual code behavior.
- Documented real Python module functions accurately in [`API.md`](API.md) without inventing functions, parameters, or endpoints.
- Performed a line-by-line documentation accuracy audit in [`DOCUMENTATION_REVIEW.md`](DOCUMENTATION_REVIEW.md) to eliminate mismatches.
- Verified installation, execution, and `pytest` runs from scratch inside an isolated virtual environment (`.venv`) in [`SETUP_TEST_REPORT.md`](SETUP_TEST_REPORT.md).
