# Task 8 – Refactoring Log (`REFACTORING_LOG.md`)

**Original Preserved File:** [`original_code/messy_code.py`](original_code/messy_code.py) (139 lines, untouched)  
**Refactored File:** [`refactored_code/clean_code.py`](refactored_code/clean_code.py)  
**Test Suite:** [`tests/test_clean_code.py`](tests/test_clean_code.py)

---

## 1. Original Program Functionality

Before writing any refactoring changes, `original_code/messy_code.py` was inspected and executed:

- Prompts for a student count between `1` and `10` (retrying on non-integers or out-of-range values).
- For each student, prompts for:
  - A non-empty student name.
  - Three subject marks (`Math`, `Science`, `English`), each `0–100`.
  - Attendance percentage (`0–100`).
- Calculates `total` (`sum` of 3 subjects) and `average` (`total / 3`).
- Maps `average` to a letter grade: `A` (`>= 90`), `B` (`>= 75`), `C` (`>= 60`), `D` (`>= 35`), or `F` (`< 35`).
- Marks status `"PASS"` only if all 3 marks are `>= 35` **and** attendance is `>= 75%`; otherwise `"FAIL"`.
- Marks scholarship `"ELIGIBLE"` only if status is `"PASS"`, `average >= 85`, and `attendance >= 90`; otherwise `"NOT ELIGIBLE"`.
- Prints each student's report and finishes with a class summary (`Total Students`, `Passed`, `Failed`, `Scholarship Eligible`, `Class Average`, and `Top Performer`).

### Code Smells in the Original File

1. **Monolithic `main()` function:** Almost the entire 139-line file lived inside one single `main()` function.
2. **Repeated input validation loops:** Five separate `while True: try: int(input(...))` loops duplicated integer parsing and range checking.
3. **Cryptic variable names:** Short names like `n`, `recs`, `p_cnt`, `f_cnt`, `s_cnt`, `all_avg`, `best_nm`, `best_av`, `nm`, `m1`, `m2`, `m3`, `att`, `tot`, `av`, `gr`, `st`, `sch`.
4. **Magic numbers:** Thresholds (`35`, `75`, `85`, `90`) were embedded inline across conditions.
5. **Tightly coupled I/O and logic:** Calculations, input prompts, and report printing were mixed together, making unit testing impossible without refactoring.

---

## 2. Step-by-Step Refactoring & Verification Results

### Step 0 – Preserve Original Code
- **Commit:** `c12b9ce` (`Add original messy Python program`)
- **Action:** Saved `Task 8/original_code/messy_code.py` (139 lines) and verified CLI execution with 2 sample students (`Ananya` -> `PASS`, `ELIGIBLE`; `Ravi` -> `FAIL`, `NOT ELIGIBLE`; `Class Average: 75.00`).

### Step 1 – Create Baseline Copy & Behavior Tests
- **Commit:** `1f62452` (`Add baseline tests`)
- **Action:** Copied `messy_code.py` into `Task 8/refactored_code/clean_code.py` and wrote 9 baseline tests in `Task 8/tests/test_clean_code.py`, including `test_clean_code_matches_messy_code_output_exactly` to verify character-for-character output parity.
- **Test Result (Before Refactoring):**
  ```text
  ======================== 9 passed, 1 warning in 0.13s =========================
  ```

### Step 2 – Extract Input Validation Functions
- **Commit:** `0a06912` (`Extract input validation function`)
- **Action:** Extracted `get_non_empty_text()` and `get_valid_int()` in `clean_code.py`, replacing all 6 duplicated `while True` input validation loops while keeping exact prompts and error messages.
- **Test Result (After Step 2):**
  ```text
  ======================== 9 passed, 1 warning in 0.08s =========================
  ```

### Step 3 – Extract Calculation & Grading Functions
- **Commit:** `847ce3e` (`Extract calculation functions`)
- **Action:** Added named constants (`MIN_PASS_MARK`, `MIN_PASS_ATTENDANCE`, `SCHOLARSHIP_MIN_AVERAGE`, `SCHOLARSHIP_MIN_ATTENDANCE`, `GRADE_THRESHOLDS`) and extracted `calculate_total_and_average()`, `determine_grade()`, `determine_status()`, and `determine_scholarship()`.
- **Test Result (After Step 3):**
  ```text
  ======================== 9 passed, 1 warning in 0.08s =========================
  ```

### Step 4 – Improve Function Names, Readability, and Unit Coverage
- **Commit:** `c1ec7d8` (`Improve function names and readability`)
- **Action:**
  - Replaced short names (`recs`, `p_cnt`, `m1`, `av`, `st`, `sch`) with clear descriptive names (`records`, `passed_count`, `marks`, `average`, `status`, `scholarship`).
  - Extracted `collect_student_record()`, `print_student_report()`, `summarize_class()`, and `print_class_summary()`.
  - Added 5 unit tests in `test_clean_code.py` directly testing `calculate_total_and_average`, `determine_grade`, `determine_status`, `determine_scholarship`, and `summarize_class`.
- **Test Result (After Step 4):**
  ```text
  ======================== 14 passed, 1 warning in 0.12s ========================
  ```

### Step 5 – Direct CLI Parity Check
- Ran `python "Task 8/refactored_code/clean_code.py"` directly with the same 2-student input (`Ananya` and `Ravi`) used on `messy_code.py`:
  - Output matched `messy_code.py` identically (`Ananya`: `270/300`, `90.00`, `A`, `PASS`, `ELIGIBLE`; `Ravi`: `180/300`, `60.00`, `C`, `FAIL`, `NOT ELIGIBLE`; `Class Average: 75.00`, `Top Performer: Ananya (90.00)`).
