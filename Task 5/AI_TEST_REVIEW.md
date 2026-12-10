# Review of AI-Generated Tests (`AI_TEST_REVIEW.md`)

**Code Under Review:** [`student_marks.py`](student_marks.py)  
**Test File Reviewed:** [`test_student_marks.py`](test_student_marks.py)

---

## 1. Function Selection Check

In the original Task 3 file (`student_marks.py`), **`get_mark(subject_name)`** (`lines 5–16`) is the **only** defined Python function. Lines 19–42 are top-level script statements (reading `student_name`, calling `get_mark()` three times, calculating `total_marks` and `average_marks`, deciding `PASS` or `FAIL`, and printing the summary).

- **Good practice followed:** The test suite did not invent fake function names like `calculate_total()` or `check_pass_fail()`. It tests `get_mark()` directly as the selected unit and uses `runpy.run_path()` to test the top-level pass/fail and calculation edge cases end-to-end without modifying the original source code.

---

## 2. Correctness & Strengths of the Tests

- **Avoids top-level `input()` blockage:** A plain `import student_marks` would immediately execute `input("Enter the student's name: ")` at import time and crash inside `pytest`. Using `ast.parse()` in `load_get_mark()` extracts and compiles only `get_mark()` from `student_marks.py`, so unit tests still run against the real function code (and immediately reflect edits during the intentional bug test).
- **Verifies both return values and printed error messages:** Using `monkeypatch` for `builtins.input` and `capsys` for standard output confirms not just what `get_mark()` returns, but also that `"Please enter a whole number."` and `"Marks must be between 0 and 100. Please try again."` are printed for the right kinds of bad input.
- **Covers required boundary & edge cases:**
  - All marks equal to `0` (`FAIL`, total `0`, average `0.00`).
  - All marks equal to `100` (`PASS`, total `300`, average `100.00`).
  - All marks equal to `35` (`PASS`, total `105`, average `35.00`).
  - One mark below `35` (`34` with two `95`s -> average `74.67`, still `FAIL`).
  - Negative marks (`-1`, `-5`, `-10`) and marks above `100` (`101`, `105`, `150`).
  - Non-numeric text (`"abc"`), decimals (`"75.5"`), empty/blank strings (`""`, `"   "`), and whitespace-padded integers (`" 90 "`).

---

## 3. Limitations & Observations Found During Review

1. **Test isolation depends on mocked `input()` exhaustion (`StopIteration`):**  
   When an intentional bug rejects a valid boundary input (`0` or `100`), `get_mark()` loops back to `input()` and triggers `StopIteration` because the mocked input iterator has no extra items. While this cleanly fails the test, it shows up as a `StopIteration` error rather than an assertion message.
2. **Script structure limits direct unit testing of `PASS`/`FAIL` logic:**  
   Because lines 19–42 are not wrapped in a separate function or `if __name__ == "__main__":` block in the original code, testing `0/0/0`, `100/100/100`, and `35/35/35` required running the full script via `runpy.run_path()`. In a future refactor, separating `calculate_result(marks)` into its own function would make unit testing even cleaner.
3. **Unchecked `student_name` input in the original program:**  
   `student_marks.py` reads `student_name = input("Enter the student's name: ")` without checking for an empty string—this is noted as a behavior of the original program rather than a test error.
4. **Local Python environment quirk:**  
   During test execution on this machine, `C:\Users\A.GOWSICKRAJAN\AppData\Local\Programs\Python\Python313\py.py` shadowed `import py` inside `pytest`. Filtering out the `Python313` root directory from `sys.path` allowed `pytest` to run without modifying any files outside the project.
