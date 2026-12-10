# Task 5 – Test Report (`TEST_REPORT.md`)

**Source Under Test:** [`student_marks.py`](student_marks.py) (copied unchanged from Task 3)  
**Test Suite:** [`test_student_marks.py`](test_student_marks.py)  
**Test Framework:** `pytest 9.2.0` on `Python 3.13.1`

---

## 1. Selected Function & Summary

The only function defined in `student_marks.py` is **`get_mark(subject_name)`** (`lines 5–16`):

- It displays `Enter marks for <subject_name> (0-100): ` and reads keyboard input.
- If the input cannot be converted to a whole number (`int`), it catches `ValueError`, prints `"Please enter a whole number."`, and asks again.
- If the whole number is between `0` and `100` inclusive (`0 <= mark <= 100`), it returns `mark`.
- Otherwise, it prints `"Marks must be between 0 and 100. Please try again."` and repeats until a valid score is entered.

Lines 19–42 of `student_marks.py` run at the top level to collect the student's name, call `get_mark()` three times, compute `total_marks` and `average_marks`, assign `"PASS"` (when all three subjects are `>= 35`) or `"FAIL"`, and print the summary.

---

## 2. Test Cases Executed (17 Total)

### Unit Tests for `get_mark(subject_name)` (12 Tests)

| Test Name | Input(s) | What It Checks |
|---|---|---|
| `test_get_mark_valid_middle_value` | `"75"` | Returns `75` and displays the expected prompt with `"Subject 1"` |
| `test_get_mark_accepts_zero_boundary` | `"0"` | Accepts lower valid boundary `0` |
| `test_get_mark_accepts_100_boundary` | `"100"` | Accepts upper valid boundary `100` |
| `test_get_mark_accepts_exact_pass_mark_35` | `"35"` | Accepts pass boundary `35` |
| `test_get_mark_accepts_mark_below_35` | `"34"` | Accepts valid mark `34` (range `0–100`) |
| `test_get_mark_rejects_negative_mark_then_accepts_valid` | `"-1"`, `"50"` | Rejects negative mark with range error, then returns `50` |
| `test_get_mark_rejects_mark_above_100_then_accepts_valid` | `"101"`, `"88"` | Rejects mark above `100` with range error, then returns `88` |
| `test_get_mark_rejects_non_numeric_text_then_accepts_valid` | `"abc"`, `"60"` | Rejects text with whole-number error, then returns `60` |
| `test_get_mark_rejects_decimal_input_then_accepts_valid` | `"75.5"`, `"75"` | Rejects decimal string (`ValueError` from `int()`), then returns `75` |
| `test_get_mark_rejects_empty_and_blank_then_accepts_valid` | `""`, `"   "`, `"42"` | Rejects empty/whitespace strings twice, then returns `42` |
| `test_get_mark_accepts_whitespace_padded_integer` | `" 90 "` | Accepts integer surrounded by spaces (`int(" 90 ") == 90`) |
| `test_get_mark_recovers_from_multiple_invalid_inputs` | `"-10"`, `"150"`, `"xyz"`, `"0"` | Recovers from multiple invalid entries and returns `0` |

### End-to-End Edge-Case Tests for `student_marks.py` (5 Tests)

| Test Name | Inputs | Expected Result |
|---|---|---|
| `test_all_marks_zero_fails` | `"Asha"`, `"0"`, `"0"`, `"0"` | Total `0`, Average `0.00`, `Result: FAIL` |
| `test_all_marks_100_passes` | `"Vikram"`, `"100"`, `"100"`, `"100"` | Total `300`, Average `100.00`, `Result: PASS` |
| `test_all_marks_exactly_35_passes` | `"Karthik"`, `"35"`, `"35"`, `"35"` | Total `105`, Average `35.00`, `Result: PASS` |
| `test_mark_below_35_fails_even_with_high_average` | `"Meena"`, `"95"`, `"34"`, `"95"` | Total `224`, Average `74.67`, `Result: FAIL` |
| `test_script_recovers_from_negative_and_above_100_marks` | `"Deepak"`, `"-5"`, `"105"`, `"40"`, `"50"`, `"60"` | Rejects `-5` and `105`, then outputs Total `150`, Average `50.00`, `Result: PASS` |

---

## 3. Run 1 – Original Code (Baseline)

**Command note:** Direct `python -m pytest` failed on this machine because a pre-existing file `C:\Users\A.GOWSICKRAJAN\AppData\Local\Programs\Python\Python313\py.py` (`from docx import Document`) shadowed `import py` inside `_pytest.compat`. Running `pytest.main(...)` with the `Python313` root folder filtered out of `sys.path` executed the test suite cleanly:

```powershell
python -c "import sys; sys.path = [p for p in sys.path if not p.rstrip('\\/').endswith('Python313')]; import pytest; raise SystemExit(pytest.main(['E:/ai/Task 5/test_student_marks.py', '-v']))"
```

**Actual Observed Output (Run 1):**

```text
============================= test session starts =============================
platform win32 -- Python 3.13.1, pytest-9.2.0, pluggy-1.7.0 -- C:\Users\A.GOWSICKRAJAN\AppData\Local\Programs\Python\Python313\python.exe
cachedir: .pytest_cache
rootdir: E:\ai
plugins: anyio-4.13.0
collecting ... collected 17 items

Task 5/test_student_marks.py::test_get_mark_valid_middle_value PASSED    [  5%]
Task 5/test_student_marks.py::test_get_mark_accepts_zero_boundary PASSED [ 11%]
Task 5/test_student_marks.py::test_get_mark_accepts_100_boundary PASSED  [ 17%]
Task 5/test_student_marks.py::test_get_mark_accepts_exact_pass_mark_35 PASSED [ 23%]
Task 5/test_student_marks.py::test_get_mark_accepts_mark_below_35 PASSED [ 29%]
Task 5/test_student_marks.py::test_get_mark_rejects_negative_mark_then_accepts_valid PASSED [ 35%]
Task 5/test_student_marks.py::test_get_mark_rejects_mark_above_100_then_accepts_valid PASSED [ 41%]
Task 5/test_student_marks.py::test_get_mark_rejects_non_numeric_text_then_accepts_valid PASSED [ 47%]
Task 5/test_student_marks.py::test_get_mark_rejects_decimal_input_then_accepts_valid PASSED [ 52%]
Task 5/test_student_marks.py::test_get_mark_rejects_empty_and_blank_then_accepts_valid PASSED [ 58%]
Task 5/test_student_marks.py::test_get_mark_accepts_whitespace_padded_integer PASSED [ 64%]
Task 5/test_student_marks.py::test_get_mark_recovers_from_multiple_invalid_inputs PASSED [ 70%]
Task 5/test_student_marks.py::test_all_marks_zero_fails PASSED           [ 76%]
Task 5/test_student_marks.py::test_all_marks_100_passes PASSED           [ 82%]
Task 5/test_student_marks.py::test_all_marks_exactly_35_passes PASSED    [ 88%]
Task 5/test_student_marks.py::test_mark_below_35_fails_even_with_high_average PASSED [ 94%]
Task 5/test_student_marks.py::test_script_recovers_from_negative_and_above_100_marks PASSED [100%]

======================== 17 passed, 1 warning in 0.13s ========================
```

---

## 4. Run 2 – Intentional Bug Test

### Intentional Bug Introduced (Temporary)

In `Task 5/student_marks.py` (`line 13`), the inclusive range check:

```python
        if 0 <= mark <= 100:
            return mark
```

was temporarily changed to a strict inequality (an off-by-one boundary bug):

```python
        if 0 < mark < 100:
            return mark
```

### Why This Bug Matters

With `0 < mark < 100`, valid boundary marks `0` and `100` are wrongly rejected, causing `get_mark()` to print `"Marks must be between 0 and 100. Please try again."` and ask for another input. Because the test mocks supply only the expected single valid boundary input, `next(values)` raises `StopIteration` and the boundary tests fail.

### Actual Observed Output (Run 2 – With Intentional Bug)

```text
Task 5/test_student_marks.py::test_get_mark_valid_middle_value PASSED    [  5%]
Task 5/test_student_marks.py::test_get_mark_accepts_zero_boundary FAILED [ 11%]
Task 5/test_student_marks.py::test_get_mark_accepts_100_boundary FAILED  [ 17%]
Task 5/test_student_marks.py::test_get_mark_accepts_exact_pass_mark_35 PASSED [ 23%]
Task 5/test_student_marks.py::test_get_mark_accepts_mark_below_35 PASSED [ 29%]
Task 5/test_student_marks.py::test_get_mark_rejects_negative_mark_then_accepts_valid PASSED [ 35%]
Task 5/test_student_marks.py::test_get_mark_rejects_mark_above_100_then_accepts_valid PASSED [ 41%]
Task 5/test_student_marks.py::test_get_mark_rejects_non_numeric_text_then_accepts_valid PASSED [ 47%]
Task 5/test_student_marks.py::test_get_mark_rejects_decimal_input_then_accepts_valid PASSED [ 52%]
Task 5/test_student_marks.py::test_get_mark_rejects_empty_and_blank_then_accepts_valid PASSED [ 58%]
Task 5/test_student_marks.py::test_get_mark_accepts_whitespace_padded_integer PASSED [ 64%]
Task 5/test_student_marks.py::test_get_mark_recovers_from_multiple_invalid_inputs FAILED [ 70%]
Task 5/test_student_marks.py::test_all_marks_zero_fails FAILED           [ 76%]
Task 5/test_student_marks.py::test_all_marks_100_passes FAILED           [ 82%]
Task 5/test_student_marks.py::test_all_marks_exactly_35_passes PASSED    [ 88%]
Task 5/test_student_marks.py::test_mark_below_35_fails_even_with_high_average PASSED [ 94%]
Task 5/test_student_marks.py::test_script_recovers_from_negative_and_above_100_marks PASSED [100%]

=========================== short test summary info ===========================
FAILED Task 5/test_student_marks.py::test_get_mark_accepts_zero_boundary - StopIteration
FAILED Task 5/test_student_marks.py::test_get_mark_accepts_100_boundary - StopIteration
FAILED Task 5/test_student_marks.py::test_get_mark_recovers_from_multiple_invalid_inputs
FAILED Task 5/test_student_marks.py::test_all_marks_zero_fails - StopIteration
FAILED Task 5/test_student_marks.py::test_all_marks_100_passes - StopIteration
=================== 5 failed, 12 passed, 1 warning in 0.41s ===================
```

Every test checking `0` or `100` failed immediately, confirming the test suite catches boundary-condition regressions.

---

## 5. Run 3 – Restored Original Function (Final Verification)

Line 13 was restored to `if 0 <= mark <= 100:`, and SHA-256 hash comparison confirmed `Task 5/student_marks.py` matches `Task 3/Task 3 └── student_marks.py` byte-for-byte (`57BF2F31733A6389C51C956CA84C334CB68866183123E9E4B4CCE04DAB372D0B`).

**Actual Observed Output (Run 3):**

```text
Task 5/test_student_marks.py::test_get_mark_valid_middle_value PASSED    [  5%]
Task 5/test_student_marks.py::test_get_mark_accepts_zero_boundary PASSED [ 11%]
Task 5/test_student_marks.py::test_get_mark_accepts_100_boundary PASSED  [ 17%]
Task 5/test_student_marks.py::test_get_mark_accepts_exact_pass_mark_35 PASSED [ 23%]
Task 5/test_student_marks.py::test_get_mark_accepts_mark_below_35 PASSED [ 29%]
Task 5/test_student_marks.py::test_get_mark_rejects_negative_mark_then_accepts_valid PASSED [ 35%]
Task 5/test_student_marks.py::test_get_mark_rejects_mark_above_100_then_accepts_valid PASSED [ 41%]
Task 5/test_student_marks.py::test_get_mark_rejects_non_numeric_text_then_accepts_valid PASSED [ 47%]
Task 5/test_student_marks.py::test_get_mark_rejects_decimal_input_then_accepts_valid PASSED [ 52%]
Task 5/test_student_marks.py::test_get_mark_rejects_empty_and_blank_then_accepts_valid PASSED [ 58%]
Task 5/test_student_marks.py::test_get_mark_accepts_whitespace_padded_integer PASSED [ 64%]
Task 5/test_student_marks.py::test_get_mark_recovers_from_multiple_invalid_inputs PASSED [ 70%]
Task 5/test_student_marks.py::test_all_marks_zero_fails PASSED           [ 76%]
Task 5/test_student_marks.py::test_all_marks_100_passes PASSED           [ 82%]
Task 5/test_student_marks.py::test_all_marks_exactly_35_passes PASSED    [ 88%]
Task 5/test_student_marks.py::test_mark_below_35_fails_even_with_high_average PASSED [ 94%]
Task 5/test_student_marks.py::test_script_recovers_from_negative_and_above_100_marks PASSED [100%]

======================== 17 passed, 1 warning in 0.09s ========================
```

All **17 tests passed** with `if 0 <= mark <= 100:` active, confirming `0` and `100` acceptance, negative and `> 100` rejection, and `PASS`/`FAIL` calculations.

---

## 6. Screenshot Proof of Execution

![VS Code terminal showing python -m pytest -v in E:\ai\Task 5 with 17 passed](screenshots/pytest-17-passed.jpg)

**What this screenshot shows:**
- **Command run:** `cd "E:\ai\Task 5"` followed by `python -m pytest -v` inside the VS Code PowerShell terminal.
- **Test collection & outcome:** `collected 17 items`, with all 17 tests in `test_student_marks.py` passing (`17 passed, 1 warning in 0.11s`).
