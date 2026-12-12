# Test Report (`TEST_REPORT.md`)

**Task:** Lesson 13 – Build a Full Feature with an Agent  
**Test Framework:** `pytest 9.2.0` on `Python 3.13.1`  
**Test Suites:** [`tests/test_student_manager.py`](tests/test_student_manager.py) (`34` tests) & [`tests/test_cli.py`](tests/test_cli.py) (`6` tests)

---

## 1. Automated `pytest` Execution

**Command executed:**

```powershell
python -m pytest "Task 13/tests" -v
```

**Actual observed output:**

```text
============================= test session starts =============================
platform win32 -- Python 3.13.1, pytest-9.2.0, pluggy-1.7.0 -- C:\Users\A.GOWSICKRAJAN\AppData\Local\Programs\Python\Python313\python.exe
cachedir: .pytest_cache
rootdir: E:\ai
plugins: anyio-4.13.0
collecting ... collected 40 items

Task 13/tests/test_cli.py::test_format_students_table_empty_and_populated PASSED [  2%]
Task 13/tests/test_cli.py::test_cli_add_display_and_persist_student PASSED [  5%]
Task 13/tests/test_cli.py::test_cli_duplicate_register_number_shows_error PASSED [  7%]
Task 13/tests/test_cli.py::test_cli_mark_validation_recovers_from_bad_inputs PASSED [ 10%]
Task 13/tests/test_cli.py::test_cli_search_and_combined_filters PASSED   [ 12%]
Task 13/tests/test_cli.py::test_cli_invalid_menu_choice_recovers PASSED  [ 15%]
Task 13/tests/test_student_manager.py::test_add_valid_student_normalizes_and_computes_fields PASSED [ 17%]
Task 13/tests/test_student_manager.py::test_duplicate_register_number_rejected_case_insensitively PASSED [ 20%]
Task 13/tests/test_student_manager.py::test_invalid_name_rejected[...] PASSED (5 cases)
Task 13/tests/test_student_manager.py::test_invalid_register_number_rejected[...] PASSED (6 cases)
Task 13/tests/test_student_manager.py::test_invalid_department_rejected[...] PASSED (4 cases)
Task 13/tests/test_student_manager.py::test_invalid_marks_rejected[...] PASSED (6 cases)
Task 13/tests/test_student_manager.py::test_pass_fail_boundaries PASSED  [ 75%]
Task 13/tests/test_student_manager.py::test_empty_marks_calculations_raise PASSED [ 77%]
Task 13/tests/test_student_manager.py::test_load_missing_file_returns_empty_list PASSED [ 80%]
Task 13/tests/test_student_manager.py::test_save_and_load_round_trip PASSED [ 82%]
Task 13/tests/test_student_manager.py::test_load_invalid_json_raises_value_error PASSED [ 85%]
Task 13/tests/test_student_manager.py::test_load_non_dict_elements_raises_value_error PASSED [ 87%]
Task 13/tests/test_student_manager.py::test_non_string_query_inputs_raise_value_error PASSED [ 90%]
Task 13/tests/test_student_manager.py::test_search_by_name_and_register_number PASSED [ 92%]
Task 13/tests/test_student_manager.py::test_filter_by_department_case_insensitive PASSED [ 95%]
Task 13/tests/test_student_manager.py::test_filter_by_status_and_invalid_status PASSED [ 97%]
Task 13/tests/test_student_manager.py::test_combined_query_students_uses_and_logic_and_does_not_mutate PASSED [100%]

======================== 40 passed, 1 warning in 0.35s ========================
```

- **Passed:** `40`
- **Failed:** `0`
- **Note:** The 1 warning is `anyio` deprecation warning from the global Python environment (`CallSpec2`), unrelated to Task 13 code.

---

## 2. Live CLI Demonstration Output (Valid & Invalid Inputs)

Executed `cli.main()` using a temporary JSON data file (removed after the demo) to verify invalid-input recovery, student registration, duplicate register-number prevention, display all, search, department/status filtering, and combined `AND` filtering:

```text
Choose an option (1-4): 9
Invalid choice. Please enter 1, 2, 3, or 4.

# Invalid empty name:
Error: Student name must be between 2 and 60 characters.

# Invalid short register number ("AB"):
Error: Register number must be 3-20 characters using letters, numbers, underscores, or hyphens.

# Invalid marks ("abc", -5, 105) then valid marks (85, 78, 92):
Please enter a whole number.
Marks must be between 0 and 100.
Marks must be between 0 and 100.
Added Ananya R (CS202601) - Total: 255, Average: 85.00, Status: PASS
Added Ravi K (CS202602) - Total: 224, Average: 74.67, Status: FAIL

# Duplicate register number ("cs202601"):
Error: Register number 'CS202601' already exists.

# Display all:
Reg No     | Name                 | Dept   | Marks         | Total | Avg    | Status
------------------------------------------------------------------------------------
CS202601   | Ananya R             | CSE    | 85, 78, 92    |   255 |  85.00 | PASS
CS202602   | Ravi K               | CSE    | 95, 34, 95    |   224 |  74.67 | FAIL

# Search "ananya":
CS202601   | Ananya R             | CSE    | 85, 78, 92    |   255 |  85.00 | PASS

# Combined filter department="cse" AND status="fail":
CS202602   | Ravi K               | CSE    | 95, 34, 95    |   224 |  74.67 | FAIL

# Invalid status filter ("MAYBE"):
Error: Status filter must be 'PASS', 'FAIL', or 'ALL'.
```

---

## 3. Screenshot Evidence Status

> [!NOTE]
> **Pending Genuine Terminal & IDE Screenshots:** See [`screenshots/CAPTURE_GUIDE.md`](screenshots/CAPTURE_GUIDE.md) for the exact screenshots to capture in VS Code and save inside `Task 13/screenshots/`. No synthetic or fabricated screenshot files were created.
