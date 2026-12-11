# Task 13 – Student Management Application with Search and Filters

**Lesson:** Lesson 13 – Build a Full Feature with an Agent  
**Language:** Python 3 (Standard Library only for application; `pytest` for automated tests)

---

## 1. Features Implemented

- **Add Student Records:** Validates `name` (`2–60` chars), `register_number` (`3–20` alphanumeric/`_`/`-`, normalized uppercase, duplicates rejected case-insensitively), `department` (`2–30` chars), and integer `marks` (`0–100` inclusive, booleans and decimals rejected).
- **Display All Students:** Formats all stored records in an aligned text table showing `Reg No`, `Name`, `Dept`, `Marks`, `Total`, `Avg`, and `Status`.
- **Search by Name or Register Number:** Case-insensitive substring matching across `name` and `register_number`.
- **Department & Status Filters:** Case-insensitive department filter (`CSE`, `ECE`, etc.) and strict `PASS`/`FAIL` status filter (`PASS` requires every mark `>= 35`).
- **Combined Search & Filters (`AND` Logic):** `query_students()` applies active search term, department, and status filters together without mutating stored records.
- **JSON Persistence:** Loads and saves student records cleanly in UTF-8 JSON (`students.json` by default).

---

## 2. Project Folder Structure

```text
Task 13/
├── README.md                          # Project overview, usage, and test results (this file)
├── SPECIFICATION.md                   # User stories, requirements, and acceptance criteria
├── IMPLEMENTATION_PLAN.md             # Approved architecture and step-by-step plan
├── DATA_MODEL.md                      # Student JSON schema and validation rules
├── API_DESIGN.md                      # Module constants, function signatures, and exceptions
├── DIFF_REVIEW.md                     # Stage-by-stage implementation diff & inspection checklist
├── TEST_REPORT.md                     # Actual pytest (40 passed) and live CLI outputs
├── HUMAN_REVIEW.md                    # Personal review, acceptance rationale, and design choices
├── student_manager.py                 # Core validation, persistence, search, and filter logic
├── cli.py                             # Interactive console menu and table display
├── screenshots/
│   └── CAPTURE_GUIDE.md               # Guide for adding genuine VS Code terminal screenshots
└── tests/
    ├── test_student_manager.py        # 34 unit tests for core business logic and persistence
    └── test_cli.py                    # 6 CLI integration tests
```

---

## 3. How to Run the Application

From inside `Task 13`:

```powershell
cd "Task 13"
python cli.py
```

*(Data is saved to `Task 13/students.json` when you add students via the menu.)*

---

## 4. How to Run the Tests

From the repository root or `Task 13`:

```powershell
python -m pytest "Task 13/tests" -v
```

### Actual Observed Test Results

- **Stage 1 (`tests/test_student_manager.py`):** `32 passed` (`0.30s`)
- **Stage 2 (`tests/test_student_manager.py` + `tests/test_cli.py`):** `38 passed` (`0.45s`)
- **Final Verification (after defensive review fixes):** **`40 passed`** (`0.35s`) — `34` unit tests + `6` CLI tests.

See [`TEST_REPORT.md`](TEST_REPORT.md) for the full test run and live CLI output.

---

## 5. Sample CLI Execution Output

```text
=== Student Management System ===
1. Add student record
2. Display all student records
3. Search and filter students
4. Exit
Choose an option (1-4): 2

Reg No     | Name                 | Dept   | Marks        | Total | Avg    | Status
-----------------------------------------------------------------------------------
CS202601   | Ananya R             | CSE    | 85, 78, 92   |   255 |  85.00 | PASS
CS202602   | Ravi K               | CSE    | 95, 34, 95   |   224 |  74.67 | FAIL

=== Student Management System ===
...
Choose an option (1-4): 3
Search name or register number (Enter for all): 
Filter by department (Enter or ALL for all): cse
Filter by status PASS/FAIL (Enter or ALL for all): pass

Reg No     | Name                 | Dept   | Marks        | Total | Avg    | Status
-----------------------------------------------------------------------------------
CS202601   | Ananya R             | CSE    | 85, 78, 92   |   255 |  85.00 | PASS
```

---

## 6. Related Documentation

- Functional Specification: [`SPECIFICATION.md`](SPECIFICATION.md)
- Implementation Plan: [`IMPLEMENTATION_PLAN.md`](IMPLEMENTATION_PLAN.md)
- Data Model & Rules: [`DATA_MODEL.md`](DATA_MODEL.md)
- API Design: [`API_DESIGN.md`](API_DESIGN.md)
- Implementation Diff & Inspection Guide: [`DIFF_REVIEW.md`](DIFF_REVIEW.md)
- Test Report & CLI Transcript: [`TEST_REPORT.md`](TEST_REPORT.md)
- Human Review & Design Decisions: [`HUMAN_REVIEW.md`](HUMAN_REVIEW.md)
- Screenshot Capture Guide: [`screenshots/CAPTURE_GUIDE.md`](screenshots/CAPTURE_GUIDE.md)
