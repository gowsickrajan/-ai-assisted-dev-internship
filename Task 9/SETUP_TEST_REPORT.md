# Fresh Environment Setup & Verification Report (`SETUP_TEST_REPORT.md`)

**Project Tested:** `Task 9/project/`  
**Python Version Used:** `Python 3.13.1`  
**Operating System:** Windows (PowerShell)

---

## 1. Setup & Installation Commands Executed

All commands were executed from inside `E:\ai\Task 9\project` following the `README.md` instructions:

```powershell
python -m venv .venv
.venv\Scripts\activate
python -m pip install --upgrade pip
pip install -r requirements.txt
python clean_code.py
python -m pytest -v
```

*(Note: `clean_code.py` requires only the Python standard library; `requirements.txt` contains `pytest>=8.0` for running the test suite.)*

---

## 2. Actual Installation Results

- **`python -m venv .venv`:** Created a clean virtual environment (`Python 3.13.1`, exit code `0`).
- **`python -m pip install --upgrade pip`:** Upgraded `pip` inside `.venv` from `24.3.1` to `26.3.1` (`Successfully installed pip-26.3.1`).
- **`pip install -r requirements.txt`:** Installed `pytest-9.2.0` and its dependencies (`colorama-0.4.6`, `iniconfig-2.3.1`, `packaging-26.4`, `pluggy-1.7.0`, `pygments-2.21.0`).

---

## 3. Program Execution Result (`python clean_code.py`)

Executed `python clean_code.py` inside `.venv` with 2 sample students (`Ananya`: `90`, `92`, `88`, `95`; `Ravi`: `80`, `30`, `70`, `85`):

```text
=== Student Term Report System ===
Enter number of students (1-10): 
--- Student 1 ---
Enter student name: Enter Math marks (0-100): Enter Science marks (0-100): Enter English marks (0-100): Enter attendance percentage (0-100): Report for Ananya:
  Total: 270/300
  Average: 90.00
  Grade: A
  Attendance: 95%
  Status: PASS
  Scholarship: ELIGIBLE

--- Student 2 ---
Enter student name: Enter Math marks (0-100): Enter Science marks (0-100): Enter English marks (0-100): Enter attendance percentage (0-100): Report for Ravi:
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

*(Exit code `0`; interactive input values were supplied via standard input.)*

---

## 4. Test Results (`python -m pytest -v` & `doctest`)

### `python -m pytest -v` (Inside `.venv`)

```text
============================= test session starts =============================
platform win32 -- Python 3.13.1, pytest-9.2.0, pluggy-1.7.0 -- E:\ai\Task 9\project\.venv\Scripts\python.exe
cachedir: .pytest_cache
rootdir: E:\ai\Task 9\project
collecting ... collected 15 items

tests/test_clean_code.py::test_single_student_pass_and_scholarship_eligible PASSED [  6%]
tests/test_clean_code.py::test_student_fails_when_attendance_below_75 PASSED [ 13%]
tests/test_clean_code.py::test_student_fails_when_one_subject_below_35 PASSED [ 20%]
tests/test_clean_code.py::test_minimum_passing_boundaries_35_marks_75_attendance PASSED [ 26%]
tests/test_clean_code.py::test_marks_zero_and_100_boundaries_accepted PASSED [ 33%]
tests/test_clean_code.py::test_scholarship_exact_threshold_85_average_90_attendance PASSED [ 40%]
tests/test_clean_code.py::test_invalid_inputs_retry_and_recover PASSED   [ 46%]
tests/test_clean_code.py::test_multiple_students_class_summary_and_top_performer PASSED [ 53%]
tests/test_clean_code.py::test_calculate_total_and_average PASSED        [ 60%]
tests/test_clean_code.py::test_calculate_total_and_average_empty_raises PASSED [ 66%]
tests/test_clean_code.py::test_determine_grade_boundaries PASSED         [ 73%]
tests/test_clean_code.py::test_determine_status_rules PASSED             [ 80%]
tests/test_clean_code.py::test_determine_scholarship_rules PASSED        [ 86%]
tests/test_clean_code.py::test_summarize_class PASSED                    [ 93%]
tests/test_clean_code.py::test_summarize_class_empty_raises PASSED       [100%]

============================= 15 passed in 0.12s ==============================
```

### `python -m doctest clean_code.py -v` (Inside `.venv`)

- Executed **9 doctest cases** across 5 documented functions (`calculate_total_and_average`, `determine_grade`, `determine_status`, `determine_scholarship`, `summarize_class`) — **9 passed** (`Test passed.`, exit code `0`).

---

## 5. Problems Found and How They Were Handled

1. **Global Python `py.py` conflict avoided by `.venv`:**  
   In earlier tasks using the global interpreter (`C:\Users\...\Python313\python.exe`), a stray `py.py` file in `Python313\` shadowed `import py` during `pytest` startup. Inside the isolated virtual environment (`E:\ai\Task 9\project\.venv`), `python -m pytest -v` ran cleanly on the first try with zero `sys.path` workarounds and zero warnings.
2. **PowerShell script execution note:**  
   In PowerShell, `.venv\Scripts\activate` invokes `Activate.ps1`. This worked directly in the test shell; `README.md` also documents the `Set-ExecutionPolicy -Scope CurrentUser RemoteSigned` fallback if another Windows machine restricts `.ps1` scripts.
3. **Self-contained test path update:**  
   Adapted `tests/test_clean_code.py` so it points solely to `project/clean_code.py` instead of referencing `Task 8/original_code/messy_code.py`, keeping `Task 9/project/` completely self-contained.
