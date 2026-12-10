# Task 5 – Tests First with AI (`Student Marks Calculator`)

**Internship:** Training Trains – AI-Assisted Development Internship  
**Task:** Task 5 – Tests First with AI  
**Source Program:** [`student_marks.py`](student_marks.py) (preserved from Task 3)  
**Test Framework:** `pytest`

---

## 1. Selected Function Explained in Simple English

The original `student_marks.py` program has one function: **`get_mark(subject_name)`**.

Its job is to safely ask the user for one subject's mark and make sure the answer is valid before returning it:

1. It runs inside a `while True:` loop so it can keep asking if the user types something wrong.
2. It asks `Enter marks for <subject_name> (0-100): ` and tries to convert the text into a whole number using `int(...)`.
3. If the user types letters (like `abc`), decimals (like `75.5`), or leaves it blank, Python raises a `ValueError`. The `except ValueError:` block catches that error, prints `"Please enter a whole number."`, and asks again.
4. If the user enters a whole number between `0` and `100` inclusive (`0 <= mark <= 100`), the function returns that mark.
5. If the number is negative (like `-1`) or greater than `100` (like `101`), it prints `"Marks must be between 0 and 100. Please try again."` and loops again.

---

## 2. Project Folder Structure

```text
Task 5/
├── README.md                # Task 5 overview and instructions (this file)
├── student_marks.py         # Unmodified copy of Task 3 student_marks.py
├── test_student_marks.py    # pytest unit and edge-case test suite (17 tests)
├── TEST_REPORT.md           # Actual test runs (baseline, intentional bug, restored) + screenshot proof
├── AI_TEST_REVIEW.md        # Review of test design, edge cases, and limitations
└── screenshots/
    └── pytest-17-passed.jpg # Terminal proof showing python -m pytest -v passing all 17 tests
```

*(Original Task 3 files in `Task 3/` remain completely untouched.)*

---

## 3. How to Run the Tests

From the `E:\ai` workspace folder:

```powershell
python -m pytest "Task 5/test_student_marks.py" -v
```

*(Note: On this Windows environment, a stray `py.py` file inside the `Python313` installation folder shadowed `import py` during `pytest` startup, so tests were executed cleanly by removing the `Python313` root folder from `sys.path` when calling `pytest.main(...)`. See [TEST_REPORT.md](TEST_REPORT.md) for the exact command and outputs.)*

---

## 4. Summary of Results

| Stage | Condition Tested | Result |
|---|---|---|
| **Run 1 (Baseline)** | Original `student_marks.py` (`0 <= mark <= 100`) | **17 passed** in `0.13s` |
| **Run 2 (Intentional Bug)** | Temporarily changed line 13 to `0 < mark < 100` | **5 failed, 12 passed** in `0.41s` (all `0` and `100` boundary tests failed) |
| **Run 3 (Restored)** | Restored original `0 <= mark <= 100` (SHA-256 verified against Task 3) | **17 passed** in `0.12s` |

---

## 5. Screenshot Proof

![VS Code terminal running python -m pytest -v in Task 5 with 17 passed](screenshots/pytest-17-passed.jpg)

---

## 6. Related Documentation

- Test suite: [`test_student_marks.py`](test_student_marks.py)
- Detailed test output & bug experiment: [`TEST_REPORT.md`](TEST_REPORT.md)
- Critical review of AI-generated tests: [`AI_TEST_REVIEW.md`](AI_TEST_REVIEW.md)
