# API Design (`API_DESIGN.md`)

**Task:** Lesson 13 – Build a Full Feature with an Agent  
**Planned Module:** `Task 13/student_manager.py` (plus CLI runner `Task 13/cli.py`)

---

## 1. Constants

- `MIN_MARK: int = 0`
- `MAX_MARK: int = 100`
- `PASS_MARK: int = 35`
- `DEFAULT_SUBJECTS: tuple[str, ...] = ("Subject 1", "Subject 2", "Subject 3")`

---

## 2. Proposed Public Functions (`student_manager.py`)

### `validate_student_fields(name: str, register_number: str, department: str, marks: list[int]) -> tuple[str, str, str, list[int]]`
- **Purpose:** Validate and normalize raw student fields before record creation.
- **Inputs:** `name`, `register_number`, `department`, `marks`.
- **Returns:** Normalized `(clean_name, upper_reg_no, clean_dept, list_of_ints)`.
- **Raises:** `ValueError` if any field is invalid, wrong type, empty, or contains out-of-range marks.

### `calculate_total_and_average(marks: list[int]) -> tuple[int, float]`
- **Purpose:** Compute total marks and 2-decimal rounded average.
- **Inputs:** Non-empty `marks: list[int]`.
- **Returns:** `(total, round(total / len(marks), 2))`.
- **Raises:** `ValueError` if `marks` is empty.

### `determine_status(marks: list[int]) -> str`
- **Purpose:** Evaluate `"PASS"` vs. `"FAIL"` (`all(m >= 35 for m in marks)`).
- **Inputs:** Non-empty `marks: list[int]`.
- **Returns:** `"PASS"` or `"FAIL"`.
- **Raises:** `ValueError` if `marks` is empty.

### `create_student_record(name: str, register_number: str, department: str, marks: list[int]) -> dict`
- **Purpose:** Build a validated student record dictionary including `total`, `average`, and `status`.
- **Inputs:** `name`, `register_number`, `department`, `marks`.
- **Returns:** Student `dict` matching `DATA_MODEL.md`.
- **Raises:** `ValueError` on invalid input.

### `add_student(records: list[dict], name: str, register_number: str, department: str, marks: list[int]) -> dict`
- **Purpose:** Create a validated student record and append it to `records` after ensuring `register_number` is unique (case-insensitive).
- **Inputs:** Existing `records: list[dict]` plus student fields.
- **Returns:** The newly created student `dict`.
- **Raises:** `ValueError` if validation fails or `register_number` already exists in `records`.

### `load_students(filepath: Path | str) -> list[dict]`
- **Purpose:** Read saved student records from a JSON file (`[]` if file does not exist).
- **Inputs:** `filepath`.
- **Returns:** `list[dict]` of student records.
- **Raises:** `ValueError` if the JSON file is malformed or does not contain a list.

### `save_students(filepath: Path | str, records: list[dict]) -> None`
- **Purpose:** Persist student records cleanly to a JSON file (`indent=2`, UTF-8), creating parent directories if needed.
- **Inputs:** `filepath`, `records`.
- **Returns:** `None`.

### `search_students(records: list[dict], search_term: str) -> list[dict]`
- **Purpose:** Return records where `search_term` (case-insensitive substring) matches `name` or `register_number`. Returns a shallow list copy of all records if `search_term.strip()` is empty.
- **Inputs:** `records`, `search_term`.
- **Returns:** Matching `list[dict]`.

### `filter_by_department(records: list[dict], department: str) -> list[dict]`
- **Purpose:** Return records matching `department` (case-insensitive exact match on trimmed strings; returns all if blank or `"ALL"`).
- **Inputs:** `records`, `department`.
- **Returns:** Matching `list[dict]`.

### `filter_by_status(records: list[dict], status: str) -> list[dict]`
- **Purpose:** Return records matching `"PASS"` or `"FAIL"` (case-insensitive; returns all if blank or `"ALL"`).
- **Inputs:** `records`, `status`.
- **Returns:** Matching `list[dict]`.
- **Raises:** `ValueError` if `status` is non-empty and not `"PASS"`, `"FAIL"`, or `"ALL"`.

### `query_students(records: list[dict], search_term: str = "", department: str = "", status: str = "") -> list[dict]`
- **Purpose:** Compose search, department filter, and status filter using logical `AND`.
- **Inputs:** `records`, optional `search_term`, `department`, `status`.
- **Returns:** Filtered `list[dict]`.
- **Raises:** `ValueError` if `status` is invalid.

---

## 3. Proposed CLI Helpers (`cli.py`)

- `format_students_table(records: list[dict]) -> str`: Formats student records cleanly for terminal display (or returns `"No matching student records found."` when empty).
- `main(data_file: Path | str | None = None) -> None`: Runs the interactive menu:
  1. Add student record
  2. Display all student records
  3. Search / filter students (by name/register number, department, and/or PASS/FAIL)
  4. Exit
