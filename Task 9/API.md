# API Reference – `clean_code.py`

**Module:** [`project/clean_code.py`](project/clean_code.py)  
**Runtime Dependencies:** Python Standard Library only (no external runtime packages)

---

## Module Constants

| Constant | Value | Description |
|---|---|---|
| `SUBJECTS` | `("Math", "Science", "English")` | Ordered subject names collected for each student |
| `MIN_PASS_MARK` | `35` | Minimum mark required in every subject to pass |
| `MIN_PASS_ATTENDANCE` | `75` | Minimum attendance percentage (`0–100`) required to pass |
| `SCHOLARSHIP_MIN_AVERAGE` | `85` | Minimum average score required for scholarship eligibility |
| `SCHOLARSHIP_MIN_ATTENDANCE` | `90` | Minimum attendance percentage required for scholarship eligibility |
| `GRADE_THRESHOLDS` | `((90, "A"), (75, "B"), (60, "C"), (35, "D"))` | Descending `(minimum_average, letter_grade)` thresholds (`< 35` maps to `"F"`) |

---

## Public Functions

### 1. `get_non_empty_text`

- **Signature:** `get_non_empty_text(prompt: str, error_message: str = "Name cannot be empty.") -> str`
- **Description:** Prompts repeatedly via `input(prompt)` and strips surrounding whitespace until a non-empty string is entered.
- **Parameters:**
  - `prompt` (`str`): Prompt message shown to the user.
  - `error_message` (`str`, optional): Message printed when the trimmed string is empty. Defaults to `"Name cannot be empty."`.
- **Return Type:** `str` — trimmed non-empty string.
- **Possible Exceptions:** `EOFError` if standard input ends unexpectedly.
- **Example Usage:**
  ```python
  name = get_non_empty_text("Enter student name: ")
  ```

---

### 2. `get_valid_int`

- **Signature:** `get_valid_int(prompt: str, min_value: int, max_value: int, range_error: str) -> int`
- **Description:** Prompts repeatedly until the user enters a whole number within `[min_value, max_value]` inclusive. Prints `"Invalid input. Enter a whole number."` on `ValueError` and `range_error` if out of bounds.
- **Parameters:**
  - `prompt` (`str`): Prompt message shown to the user.
  - `min_value` (`int`): Minimum accepted integer (inclusive).
  - `max_value` (`int`): Maximum accepted integer (inclusive).
  - `range_error` (`str`): Message printed when the integer is outside `[min_value, max_value]`.
- **Return Type:** `int` — validated integer within `[min_value, max_value]`.
- **Possible Exceptions:** `EOFError` if standard input ends unexpectedly.
- **Example Usage:**
  ```python
  math_mark = get_valid_int("Enter Math marks (0-100): ", 0, 100, "Marks must be between 0 and 100.")
  ```

---

### 3. `calculate_total_and_average`

- **Signature:** `calculate_total_and_average(marks: list[int]) -> tuple[int, float]`
- **Description:** Calculates the sum of `marks` and the arithmetic mean `total / len(marks)`.
- **Parameters:**
  - `marks` (`list[int]`): Non-empty list of integer subject marks.
- **Return Type:** `tuple[int, float]` — `(total, average)`.
- **Possible Exceptions:** `ZeroDivisionError` if `marks` is empty `[]`.
- **Example Usage:**
  ```python
  total, average = calculate_total_and_average([90, 80, 70])
  # total == 240, average == 80.0
  ```

---

### 4. `determine_grade`

- **Signature:** `determine_grade(average: float) -> str`
- **Description:** Maps an average score to a letter grade using `GRADE_THRESHOLDS`: `"A"` (`>= 90`), `"B"` (`>= 75`), `"C"` (`>= 60`), `"D"` (`>= 35`), or `"F"` (`< 35`).
- **Parameters:**
  - `average` (`float`): Average score.
- **Return Type:** `str` — one of `"A"`, `"B"`, `"C"`, `"D"`, `"F"`.
- **Possible Exceptions:** `TypeError` if `average` cannot be compared to integers (e.g., `None`).
- **Example Usage:**
  ```python
  grade = determine_grade(85.0)  # "B"
  ```

---

### 5. `determine_status`

- **Signature:** `determine_status(marks: list[int], attendance: int) -> str`
- **Description:** Evaluates term pass/fail status. Returns `"PASS"` only when every mark in `marks` is `>= 35` (`MIN_PASS_MARK`) and `attendance >= 75` (`MIN_PASS_ATTENDANCE`); otherwise returns `"FAIL"`.
- **Parameters:**
  - `marks` (`list[int]`): List of subject marks.
  - `attendance` (`int`): Attendance percentage (`0–100`).
- **Return Type:** `str` — `"PASS"` or `"FAIL"`.
- **Possible Exceptions:** `TypeError` if `marks` is not iterable or values are non-numeric.
- **Example Usage:**
  ```python
  status = determine_status([80, 30, 90], 85)  # "FAIL"
  ```

---

### 6. `determine_scholarship`

- **Signature:** `determine_scholarship(status: str, average: float, attendance: int) -> str`
- **Description:** Checks scholarship eligibility. Returns `"ELIGIBLE"` only when `status == "PASS"`, `average >= 85` (`SCHOLARSHIP_MIN_AVERAGE`), and `attendance >= 90` (`SCHOLARSHIP_MIN_ATTENDANCE`); otherwise returns `"NOT ELIGIBLE"`.
- **Parameters:**
  - `status` (`str`): Result status (`"PASS"` or `"FAIL"`).
  - `average` (`float`): Student's average score.
  - `attendance` (`int`): Attendance percentage (`0–100`).
- **Return Type:** `str` — `"ELIGIBLE"` or `"NOT ELIGIBLE"`.
- **Possible Exceptions:** `TypeError` if `average` or `attendance` cannot be compared to integers.
- **Example Usage:**
  ```python
  scholarship = determine_scholarship("PASS", 85.0, 90)  # "ELIGIBLE"
  ```

---

### 7. `collect_student_record`

- **Signature:** `collect_student_record(student_number: int) -> dict`
- **Description:** Interactively prompts for one student's name, marks for `Math`, `Science`, and `English` (`0–100`), and attendance (`0–100`), then computes total, average, grade, status, and scholarship eligibility.
- **Parameters:**
  - `student_number` (`int`): 1-based student index displayed in the header `--- Student <student_number> ---`.
- **Return Type:** `dict` — keys: `"name"`, `"marks"`, `"attendance"`, `"total"`, `"average"`, `"grade"`, `"status"`, `"scholarship"`.
- **Possible Exceptions:** `EOFError` if standard input ends unexpectedly.
- **Example Usage:**
  ```python
  record = collect_student_record(1)
  ```

---

### 8. `print_student_report`

- **Signature:** `print_student_report(record: dict) -> None`
- **Description:** Prints a formatted multi-line report for a single student record dictionary.
- **Parameters:**
  - `record` (`dict`): Student dictionary containing `"name"`, `"total"`, `"average"`, `"grade"`, `"attendance"`, `"status"`, and `"scholarship"`.
- **Return Type:** `None`.
- **Possible Exceptions:** `KeyError` if a required key is missing from `record`; `ValueError`/`TypeError` if `"average"` is not numeric when formatted with `:.2f`.
- **Example Usage:**
  ```python
  print_student_report(record)
  ```

---

### 9. `summarize_class`

- **Signature:** `summarize_class(records: list[dict]) -> dict`
- **Description:** Computes class-level totals and averages across all student records and identifies the top performer by highest `"average"` (ties keep the first student encountered).
- **Parameters:**
  - `records` (`list[dict]`): Non-empty list of student record dictionaries containing `"name"`, `"average"`, `"status"`, and `"scholarship"`.
- **Return Type:** `dict` — keys: `"total_students"`, `"passed"`, `"failed"`, `"scholarship_eligible"`, `"class_average"`, `"top_name"`, `"top_average"`.
- **Possible Exceptions:** `ZeroDivisionError` if `records` is empty `[]`; `KeyError` if any required key is missing.
- **Example Usage:**
  ```python
  summary = summarize_class(records)
  ```

---

### 10. `print_class_summary`

- **Signature:** `print_class_summary(summary: dict) -> None`
- **Description:** Prints the formatted `=== Class Summary ===` report block.
- **Parameters:**
  - `summary` (`dict`): Summary dictionary produced by `summarize_class()`.
- **Return Type:** `None`.
- **Possible Exceptions:** `KeyError` if any required key is missing from `summary`.
- **Example Usage:**
  ```python
  print_class_summary(summary)
  ```

---

### 11. `main`

- **Signature:** `main() -> None`
- **Description:** Entry point for the interactive Student Term Report System CLI. Prompts for `1–10` students, collects and prints each student's report, and prints the final class summary.
- **Parameters:** None.
- **Return Type:** `None`.
- **Possible Exceptions:** `EOFError` if standard input closes while reading input.
- **Example Usage:**
  ```python
  if __name__ == "__main__":
      main()
  ```
