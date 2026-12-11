# Human Review & Acceptance Notes (`HUMAN_REVIEW.md`)

**Task:** Lesson 13 – Build a Full Feature with an Agent  
**Reviewed Files:** [`student_manager.py`](student_manager.py), [`cli.py`](cli.py), [`tests/test_student_manager.py`](tests/test_student_manager.py), [`tests/test_cli.py`](tests/test_cli.py), and planning documents.

---

## 1. What I Personally Reviewed

- Checked all implemented modules against [`SPECIFICATION.md`](SPECIFICATION.md), [`DATA_MODEL.md`](DATA_MODEL.md), and [`API_DESIGN.md`](API_DESIGN.md) to verify every planned field, constraint, and function signature matched.
- Inspected input validation in `student_manager.py` (`validate_student_fields`), including string stripping, length checks, `REGISTER_PATTERN`, uppercase normalization, duplicate register-number checks, `bool` exclusion (`isinstance(mark, bool)`), and `0–100` integer bounds.
- Checked `determine_status()` (`PASS` only if every mark `>= 35`), `load_students()` / `save_students()` JSON error handling, and `query_students()` `AND` filter composition.
- Reviewed CLI error recovery (`handle_add_student`, `handle_search_and_filter`, `prompt_mark`) and fixed a minor table column alignment width (`Marks` width `12` -> `13` so `"100, 100, 100"` aligns cleanly) plus non-dict JSON list and non-string filter guards.
- Executed all 40 `pytest` tests and a live CLI demonstration covering registration, duplicate rejection, search, and combined filters.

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
