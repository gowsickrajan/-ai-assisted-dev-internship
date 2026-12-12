# Human Review & Acceptance Notes (`HUMAN_REVIEW.md`)

**Task:** Lesson 13 – Build a Full Feature with an Agent  
**Reviewed Files:** [`student_manager.py`](student_manager.py), [`cli.py`](cli.py), [`tests/test_student_manager.py`](tests/test_student_manager.py), [`tests/test_cli.py`](tests/test_cli.py), and planning documents.

---

## 1. My Understanding & What I Personally Reviewed

- Checked all implemented modules against [`SPECIFICATION.md`](SPECIFICATION.md), [`DATA_MODEL.md`](DATA_MODEL.md), and [`API_DESIGN.md`](API_DESIGN.md) to verify every planned field, constraint, and function signature matched.
- Confirmed I understand how the app separates pure data/business functions (`student_manager.py`) from terminal prompts and formatting (`cli.py`), how `register_number` uniqueness prevents duplicates case-insensitively, and how `query_students()` chains `search_students`, `filter_by_department`, and `filter_by_status` with `AND` logic.
- Inspected input validation in `student_manager.py` (`validate_student_fields`), including string stripping, length checks, `REGISTER_PATTERN`, `bool` exclusion (`isinstance(mark, bool)`), and `0–100` integer bounds.
- Checked `determine_status()` (`PASS` only if every mark `>= 35`) and `load_students()` / `save_students()` JSON error handling.
- **Corrections made during review:**
  - Updated `load_students()` to reject JSON lists containing non-dictionary entries (`ValueError`).
  - Added `isinstance(..., str)` guards in `search_students()`, `filter_by_department()`, and `filter_by_status()` so `None` or non-string filter inputs raise `ValueError` instead of `AttributeError`.
  - Widened the `Marks` column in `cli.py`'s `format_students_table()` (`12` -> `13`) so `"100, 100, 100"` aligns cleanly.
  - Added `.gitignore` and `requirements.txt` so the folder is ready as a standalone `student-management-agent-feature` repository.
- Executed all 40 `pytest` tests (`40 passed`) and a live CLI run with both valid and invalid inputs (empty name, short register number, `"abc"`, `-5`, `105`, duplicate ID, invalid status `"MAYBE"`).

---

## 2. Why I Accepted the Implementation

- **Matches the approved plan:** Every functional requirement (`FR-1` to `FR-9`) and acceptance criterion in `SPECIFICATION.md` is implemented cleanly using only the Python standard library (`json`, `pathlib`, `re`).
- **Strong automated verification:** All 40 tests in `tests/test_student_manager.py` and `tests/test_cli.py` pass without mocking away core business logic.
- **No leftover clutter or side effects:** `cli.main(data_file=...)` accepts a path parameter so tests use `tmp_path` and never pollute the project folder with test JSON files.

---

## 3. Important Design Choices

1. **Separating logic (`student_manager.py`) from terminal I/O (`cli.py`):** Kept validation, persistence, search, and filters as pure Python functions so they can be tested directly and reused outside a terminal.
2. **Normalizing `register_number` to uppercase (`cs202601` -> `CS202601`):** Prevents accidental duplicates caused solely by casing differences while keeping display consistent.
3. **Explicit `bool` guard in mark validation:** Because `isinstance(True, int)` is `True` in Python, checking `isinstance(mark, bool)` ensures booleans cannot slip in as `1` or `0`.
4. **Composable `AND` filtering (`query_students`):** Chaining `search_students`, `filter_by_department`, and `filter_by_status` lets each rule remain small, reusable, and easy to test alone or together.

---

## 4. What I Would Do Differently Next Time

- **Validate name/register number immediately in the CLI:** Currently `handle_add_student()` asks for all fields and 3 marks before validating `name` and `register_number`; validating each field as soon as it is entered would give faster feedback to interactive users.
- **Support updating and deleting records:** Adding edit/delete commands in `cli.py` and `student_manager.py` would make the manager more complete for real day-to-day use.
- **Use SQLite for larger datasets:** JSON works well for small class lists, but SQLite would scale better and support indexed queries if the student count grew into the thousands.
