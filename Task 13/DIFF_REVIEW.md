# Implementation Diff Review (`DIFF_REVIEW.md`)

**Task:** Lesson 13 – Build a Full Feature with an Agent  
**Scope:** Summary of all staged changes implemented after plan approval, test evidence at each stage, and what to inspect before accepting or committing changes.

---

## 1. Stage-by-Stage Changes & Verification

### Stage 1 – Core Business Logic & Unit Tests
- **Files Created:**
  - [`student_manager.py`](student_manager.py)
  - [`tests/test_student_manager.py`](tests/test_student_manager.py)
- **Important Code & Design Highlights:**
  - Implemented `validate_student_fields()` enforcing string types, trimmed length bounds, `REGISTER_PATTERN` (`^[A-Za-z0-9_-]{3,20}$`) normalized to uppercase, and strict integer checks (`not isinstance(mark, bool)` and `0 <= mark <= 100`).
  - Implemented `determine_status()` returning `"PASS"` only when `all(mark >= 35 for mark in marks)`.
  - Implemented `add_student()` with case-insensitive duplicate `register_number` rejection before mutating `records`.
  - Implemented `load_students()` / `save_students()` (JSON UTF-8, missing file -> `[]`, malformed JSON -> `ValueError`).
  - Implemented `search_students()`, `filter_by_department()`, `filter_by_status()`, and combined `query_students()` using sequential `AND` filtering.
- **Why Made:** Keeps all validation, calculations, persistence, and filtering decoupled from terminal I/O so business logic is fast and deterministic to test.
- **Tests Executed:** `pytest` on `Task 13/tests/test_student_manager.py` -> **`32 passed` (`0.30s`)**.

---

### Stage 2 – Console CLI & Integration Tests
- **Files Created:**
  - [`cli.py`](cli.py)
  - [`tests/test_cli.py`](tests/test_cli.py)
- **Important Code & Design Highlights:**
  - Added `format_students_table()` for aligned terminal output (and friendly empty-state message).
  - Added `prompt_mark()` loop catching `ValueError` on non-integers and enforcing `0–100`.
  - Added `handle_add_student()` and `handle_search_and_filter()` catching `ValueError` cleanly so duplicate register numbers or invalid status filters print clear errors instead of crashing the menu.
  - Added `main(data_file=None)` accepting an injectable path so `tests/test_cli.py` uses `tmp_path` without touching `Task 13/students.json`.
- **Why Made:** Delivers the full interactive user workflow defined in `SPECIFICATION.md` while keeping CLI tests isolated and repeatable.
- **Tests Executed:** `pytest` on `Task 13/tests/` -> **`38 passed` (`0.45s`)** (`32` unit + `6` CLI tests).

---

### Stage 3 – Documentation & Live CLI Smoke Verification
- **Files Created:**
  - [`README.md`](README.md)
  - [`DIFF_REVIEW.md`](DIFF_REVIEW.md)
- **Live Verification:** Ran `cli.main()` interactively against a temporary JSON path (`Ananya R` -> `PASS`, `Ravi K` -> `FAIL`, display all, and combined `cse` + `pass` filter) and verified output formatting.
- **Planning Docs Preserved:** `SPECIFICATION.md`, `IMPLEMENTATION_PLAN.md`, `DATA_MODEL.md`, and `API_DESIGN.md` were preserved untouched.

---

### Stage 4 – Code Review Fixes, Additional Documentation & Final Verification
- **Files Updated / Created:**
  - [`student_manager.py`](student_manager.py): Updated `load_students()` (`lines 126–128`) to reject JSON lists containing non-dict items, and added `isinstance(..., str)` guards in `search_students()` (`lines 140–141`), `filter_by_department()` (`lines 155–156`), and `filter_by_status()` (`lines 169–170`) so invalid non-string inputs raise `ValueError` rather than `AttributeError`.
  - [`cli.py`](cli.py): Widened the `Marks` column in `format_students_table()` (`lines 21–30`) from `12` to `13` characters so `"100, 100, 100"` aligns cleanly.
  - [`tests/test_student_manager.py`](tests/test_student_manager.py): Added `test_load_non_dict_elements_raises_value_error` and `test_non_string_query_inputs_raise_value_error`.
  - [`TEST_REPORT.md`](TEST_REPORT.md), [`HUMAN_REVIEW.md`](HUMAN_REVIEW.md), [`screenshots/CAPTURE_GUIDE.md`](screenshots/CAPTURE_GUIDE.md), [`README.md`](README.md), [`.gitignore`](.gitignore), and [`requirements.txt`](requirements.txt) (preparing `Task 13` for standalone publication as `student-management-agent-feature`).
- **Tests Executed:** `python -m pytest -v` inside `E:\ai\Task 13` -> **`40 passed, 1 warning in 0.33s`** (`34` unit + `6` CLI tests), plus live CLI valid/invalid input run.

---

## 2. What You Should Personally Inspect Before Accepting

1. **Validation & Edge-Case Rules (`student_manager.py`, lines 14–53):**
   - Confirm the length bounds (`name`: `2–60`, `register_number`: `3–20`, `department`: `2–30`) and `bool` exclusion match your expectations.
   - Confirm normalizing `register_number` to uppercase (`cs202601` -> `CS202601`) is desirable for your workflow.
2. **PASS/FAIL Threshold (`student_manager.py`, lines 9, 64–69):**
   - Confirm `PASS_MARK = 35` and that every mark must be `>= 35` (`[95, 34, 95]` -> `FAIL`).
3. **Combined Search & Filter Behavior (`student_manager.py`, lines 177–189):**
   - Verify `query_students()` chains `search_students` (`name` OR `register_number`), `filter_by_department`, and `filter_by_status` with `AND` logic, and that invalid status or non-string filter inputs raise `ValueError`.
4. **CLI File Persistence (`cli.py`, lines 12, 60, 88):**
   - Note that running `python cli.py` interactively creates `Task 13/students.json`. If you test manually before committing, delete any sample `students.json` (or add `students.json` to `.gitignore`) if you don't want demo data committed.
5. **Alignment with Planning Docs:**
   - Check that the split into `tests/test_student_manager.py` and `tests/test_cli.py` satisfies both the approved design and your final requirements.
6. **Re-run Tests & Inspect Diff Yourself:**
   - Run `python -m pytest "Task 13/tests" -v` and `git status` before staging or committing anything.
