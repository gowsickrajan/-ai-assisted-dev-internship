A Python CLI application that registers student records, validates marks (0–100), persists data in JSON, and searches or filters students by name, register number, department, and PASS/FAIL status.

# Student Management Application (`student-management-agent-feature`)

**Lesson:** Lesson 13 – Build a Full Feature with an Agent  
**Language:** Python 3 (Standard Library only for the application; `pytest` for automated tests)

---

## 1. Features Implemented

- **Add Student Records:** Validates `name` (`2–60` chars), `register_number` (`3–20` alphanumeric/`_`/`-`, normalized uppercase, duplicates rejected case-insensitively), `department` (`2–30` chars), and integer `marks` (`0–100` inclusive, booleans and decimals rejected).
- **Display All Students:** Formats all stored records in an aligned text table (`Reg No`, `Name`, `Dept`, `Marks`, `Total`, `Avg`, `Status`).
- **Search by Name or Register Number:** Case-insensitive substring matching across `name` and `register_number`.
- **Department & Status Filters:** Case-insensitive department filter (`CSE`, `ECE`, etc.) and strict `PASS`/`FAIL` status filter (`PASS` requires every mark `>= 35`).
- **Combined Search & Filters (`AND` Logic):** `query_students()` chains active search term, department, and status filters together without mutating stored records.
- **JSON Persistence:** Loads and saves student records in UTF-8 JSON (`students.json` by default).

---

## 2. Project Folder Structure

```text
student-management-agent-feature/      (Task 13/)
├── README.md                          # Project overview, setup, and test results (this file)
├── .gitignore                         # Excludes .venv/, __pycache__/, .pytest_cache/, students.json
├── requirements.txt                   # Test dependency (pytest>=8.0); app uses stdlib only
├── SPECIFICATION.md                   # User stories, requirements, and acceptance criteria
├── IMPLEMENTATION_PLAN.md             # Approved architecture and step-by-step plan
├── DATA_MODEL.md                      # Student JSON schema and validation rules
├── API_DESIGN.md                      # Module constants, function signatures, and exceptions
├── DIFF_REVIEW.md                     # Stage-by-stage implementation diff & inspection checklist
├── TEST_REPORT.md                     # Actual pytest (40 passed) and live valid/invalid CLI outputs
├── HUMAN_REVIEW.md                    # Personal understanding, corrections, choices, and lessons learned
├── student_manager.py                 # Core validation, persistence, search, and filter logic
├── cli.py                             # Interactive console menu and table display
├── screenshots/
│   └── CAPTURE_GUIDE.md               # Guide for adding genuine VS Code terminal screenshots
└── tests/
    ├── test_student_manager.py        # 34 unit tests for core business logic and persistence
    └── test_cli.py                    # 6 CLI integration tests
```

---

## 3. Copy-Paste Setup & Installation

**Prerequisites:** Python `3.10+` (verified on Python `3.13.1`). `student_manager.py` and `cli.py` use only the Python standard library; `requirements.txt` installs `pytest` for running tests.

### Windows (PowerShell)

```powershell
git clone https://github.com/gowsickrajan/student-management-agent-feature.git
cd student-management-agent-feature
python -m venv .venv
.venv\Scripts\activate
python -m pip install --upgrade pip
pip install -r requirements.txt
```

### macOS / Linux

```bash
git clone https://github.com/gowsickrajan/student-management-agent-feature.git
cd student-management-agent-feature
python3 -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
pip install -r requirements.txt
```

*(If running locally inside `E:\ai\Task 13` before pushing to the separate repository, start at `cd "E:\ai\Task 13"` and skip `git clone`.)*

---

## 4. Copy-Paste Execution & Testing Commands

### Run the Application

```powershell
python cli.py
```

*(Creates/updates `students.json` in the project directory when adding records via the menu.)*

### Run All Tests

```powershell
python -m pytest -v
```

### Actual Observed Test Results

- **Stage 1 (`tests/test_student_manager.py`):** `32 passed` (`0.30s`)
- **Stage 2 (`tests/test_student_manager.py` + `tests/test_cli.py`):** `38 passed` (`0.45s`)
- **Final Verification (after defensive review fixes):** **`40 passed, 1 warning`** (`0.33s`) — `34` unit tests + `6` CLI tests, `0 failed`.

See [`TEST_REPORT.md`](TEST_REPORT.md) for the full `pytest` output and live valid/invalid CLI demonstration.

---

## 5. Sample CLI Execution Output

```text
=== Student Management System ===
1. Add student record
2. Display all student records
3. Search and filter students
4. Exit
Choose an option (1-4): 2

Reg No     | Name                 | Dept   | Marks         | Total | Avg    | Status
------------------------------------------------------------------------------------
CS202601   | Ananya R             | CSE    | 85, 78, 92    |   255 |  85.00 | PASS
CS202602   | Ravi K               | CSE    | 95, 34, 95    |   224 |  74.67 | FAIL

=== Student Management System ===
...
Choose an option (1-4): 3
Search name or register number (Enter for all): 
Filter by department (Enter or ALL for all): cse
Filter by status PASS/FAIL (Enter or ALL for all): pass

Reg No     | Name                 | Dept   | Marks         | Total | Avg    | Status
------------------------------------------------------------------------------------
CS202601   | Ananya R             | CSE    | 85, 78, 92    |   255 |  85.00 | PASS
```

---

## 6. Screenshot Evidence

Genuine VS Code terminal screenshots should be placed inside `screenshots/` following [`screenshots/CAPTURE_GUIDE.md`](screenshots/CAPTURE_GUIDE.md). *(Pending user capture—no synthetic screenshots are included.)*

---

## 7. How AI Was Used & What I Personally Reviewed

### How AI Was Used
1. **Planning first:** Drafted [`SPECIFICATION.md`](SPECIFICATION.md), [`IMPLEMENTATION_PLAN.md`](IMPLEMENTATION_PLAN.md), [`DATA_MODEL.md`](DATA_MODEL.md), and [`API_DESIGN.md`](API_DESIGN.md) before writing Python code.
2. **Staged implementation:** Implemented `student_manager.py` + unit tests first (`32 passed`), then `cli.py` + CLI tests (`38 passed`).
3. **Human review & refinement:** Reviewed diffs in [`DIFF_REVIEW.md`](DIFF_REVIEW.md) and [`HUMAN_REVIEW.md`](HUMAN_REVIEW.md), caught edge cases, and re-verified all `40` tests plus valid/invalid CLI workflows.

### What I Personally Reviewed
- Checked every function signature, type hint, and return schema against `DATA_MODEL.md` and `API_DESIGN.md`.
- Verified validation rules (`bool` exclusion on marks, uppercase `register_number` normalization, duplicate prevention, and `0–100` inclusive range).
- Added non-dict JSON list element validation in `load_students()`, non-string guards in query functions, and fixed the `Marks` column width (`12` -> `13`) in `cli.py`.
- Verified live CLI handling of both invalid inputs (empty name, short register number, `"abc"`, `-5`, `105`, duplicate ID, invalid status `"MAYBE"`) and valid queries.

---

## 8. What I Learned

- **Plan before coding:** Defining the schema and function contracts first prevented rewrites between the logic layer and CLI.
- **Keep pure logic separate from `input()`/`print()`:** Testing `student_manager.py` directly made edge-case coverage fast and deterministic.
- **Always review AI diffs for edge cases:** Explicitly guarding against `bool` integers (`True == 1`), `None` filter inputs, and malformed JSON lists caught subtle bugs before release.

---

## 9. Related Documentation

- [`SPECIFICATION.md`](SPECIFICATION.md) — User stories, requirements, and acceptance criteria
- [`IMPLEMENTATION_PLAN.md`](IMPLEMENTATION_PLAN.md) — Architecture rationale and step-by-step plan
- [`DATA_MODEL.md`](DATA_MODEL.md) — Student record schema and validation rules
- [`API_DESIGN.md`](API_DESIGN.md) — Public functions, parameters, return values, and exceptions
- [`DIFF_REVIEW.md`](DIFF_REVIEW.md) — Stage-by-stage implementation diff review
- [`TEST_REPORT.md`](TEST_REPORT.md) — Actual `pytest` and valid/invalid CLI test outputs
- [`HUMAN_REVIEW.md`](HUMAN_REVIEW.md) — Personal understanding, corrections, and lessons learned
- [`screenshots/CAPTURE_GUIDE.md`](screenshots/CAPTURE_GUIDE.md) — Guide for genuine VS Code screenshots
