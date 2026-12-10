# Task 8 – Refactor Safely

**Internship:** Training Trains – AI-Assisted Development Internship  
**Task:** Task 8 – Refactor Safely  
**Repository:** https://github.com/gowsickrajan/-ai-assisted-dev-internship (verified publicly accessible: HTTP `200`)

---

## 1. Task Objective

Practice safe, test-driven refactoring of a ~140-line working Python script with AI assistance: write behavior tests first, break a monolithic script into clean single-purpose functions in small steps, run `pytest` after every change, and commit each logical step with a clear Git message without changing external program behavior.

---

## 2. Original Code and Its Problems

Because the existing Python scripts in Tasks 3–6 were either small (~42 lines), test suites, or open-source reference code, I created a separate 139-line practice program in [`original_code/messy_code.py`](original_code/messy_code.py) (a Student Term Report & Scholarship System) and preserved it untouched.

**Problems in `original_code/messy_code.py`:**
- **Single monolithic `main()`:** All input collection, validation, calculations, and printing lived inside one long function.
- **Duplicated validation loops:** Five copy-pasted `while True: try: int(input(...))` loops plus a separate empty-name loop.
- **Unclear variable names:** Cryptic abbreviations (`recs`, `p_cnt`, `f_cnt`, `s_cnt`, `m1`, `m2`, `m3`, `av`, `gr`, `st`, `sch`).
- **Magic numbers:** Pass (`35`), attendance (`75`), and scholarship (`85`, `90`) thresholds were hardcoded inline.
- **Hard to unit test:** Business logic could not be imported or tested independently from `input()` and `print()`.

---

## 3. Refactoring Changes Made

In [`refactored_code/clean_code.py`](refactored_code/clean_code.py), the monolithic code was refactored step by step into clear constants and focused functions:

- **Constants:** `SUBJECTS`, `MIN_PASS_MARK`, `MIN_PASS_ATTENDANCE`, `SCHOLARSHIP_MIN_AVERAGE`, `SCHOLARSHIP_MIN_ATTENDANCE`, `GRADE_THRESHOLDS`.
- **Input Validation Helpers:** `get_non_empty_text()`, `get_valid_int()`.
- **Pure Calculation Helpers:** `calculate_total_and_average()`, `determine_grade()`, `determine_status()`, `determine_scholarship()`, `summarize_class()`.
- **I/O & Orchestration Helpers:** `collect_student_record()`, `print_student_report()`, `print_class_summary()`, and a concise `main()`.
- **Behavior Preservation:** Verified via `test_clean_code_matches_messy_code_output_exactly`, confirming identical stdout for `messy_code.py` and `clean_code.py`.

---

## 4. Folder Structure & How to View / Run

```text
Task 8/
├── README.md                        # Task 8 overview and results (this file)
├── REFACTORING_LOG.md               # Step-by-step refactoring log and observed outputs
├── original_code/
│   └── messy_code.py                # Unmodified 139-line baseline program
├── refactored_code/
│   └── clean_code.py                # Clean, modular refactored program
└── tests/
    └── test_clean_code.py           # 14 pytest regression and unit tests
```

### Run the Refactored Program

```powershell
python "Task 8/refactored_code/clean_code.py"
```

### Run the Tests

```powershell
python -m pytest "Task 8/tests/test_clean_code.py" -v
```

*(Note: On this local Windows machine, a stray `py.py` in the `Python313` root folder shadowed `import py` in `_pytest.compat`, so `pytest` was run by filtering `Python313` root out of `sys.path` when invoking `pytest.main(...)`.)*

---

## 5. Actual Test Results (Before and After Refactoring)

| Stage | Tests Run | Result |
|---|---|---|
| **Baseline (before refactoring)** | 9 behavior + parity tests | **9 passed** (`0.13s`) |
| **Step 1 (input validation extracted)** | 9 behavior + parity tests | **9 passed** (`0.08s`) |
| **Step 2 (calculation functions extracted)** | 9 behavior + parity tests | **9 passed** (`0.08s`) |
| **Step 3 (naming, summary helpers & unit tests)** | 9 behavior/parity + 5 unit tests | **14 passed** (`0.12s`) |

---

## 6. Git Commit History (Task 8)

1. `c12b9ce` — `Add original messy Python program`
2. `1f62452` — `Add baseline tests`
3. `0a06912` — `Extract input validation function`
4. `847ce3e` — `Extract calculation functions`
5. `c1ec7d8` — `Improve function names and readability`
6. *(Final documentation commit)* — `Add refactoring documentation`

---

## 7. What I Learned

- **Write tests before refactoring:** Having automated behavior tests (and an exact output parity test against `messy_code.py`) gave immediate confidence after every edit.
- **Small commits reduce risk:** Refactoring one concern per commit (validation first, calculations second, naming/formatting third) keeps changes easy to inspect and revert if a test breaks.
- **Pure functions are easier to test:** Separating calculations (`determine_grade`, `determine_status`, `summarize_class`) from `input()` and `print()` allows fast, direct unit tests without mocking keyboard input.
- **Readable code uses clear names and constants:** Replacing magic numbers and abbreviations (`m1`, `av`, `st`) with `MIN_PASS_MARK` and `average` makes the code self-explanatory for any teammate.
