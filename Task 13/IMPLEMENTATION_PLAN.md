# Implementation Plan (`IMPLEMENTATION_PLAN.md`)

**Task:** Lesson 13 – Build a Full Feature with an Agent  
**Target Directory:** `E:\ai\Task 13`

---

## 1. Design Selection & Rationale

- **Modular Separation (`student_manager.py` + `cli.py`):**  
  Separating pure business logic and JSON persistence (`student_manager.py`) from terminal I/O (`cli.py`) keeps every validation, calculation, search, and filter function easy to unit-test directly without mocking `input()` on every test, while still supporting end-to-end CLI tests.
- **Python Standard Library Only for Application Code:**  
  Using `json`, `pathlib`, `re`, and `typing` avoids unnecessary third-party runtime dependencies, matches the internship repository's standard-library pattern, and runs anywhere with Python 3.10+. `pytest` is the only test dependency.
- **Composable Search & Filter Pipeline (`AND` Composition):**  
  Individual functions (`search_students`, `filter_by_department`, `filter_by_status`) handle single criteria cleanly, and `query_students` chains active filters sequentially so search + department + status work identically whether used alone or combined.

---

## 2. How Search and Filters Work Together

`query_students(records, search_term="", department="", status="")` filters in three sequential stages:

1. **Search stage:** If `search_term.strip()` is non-empty, keep records where the lowercase query appears in `record["name"].lower()` **or** `record["register_number"].lower()`.
2. **Department filter stage:** If `department.strip()` is non-empty (and not `"ALL"`), keep records where `record["department"].lower() == department.strip().lower()`.
3. **Status filter stage:** If `status.strip()` is non-empty (and not `"ALL"`), validate it is `"PASS"` or `"FAIL"` (case-insensitive) and keep matching records.

Blank/omitted arguments act as no-ops, returning all remaining matches without altering the original `records` list.

---

## 3. Planned Files to Create (Upon Approval)

| File Path | Purpose |
|---|---|
| `Task 13/student_manager.py` | Validation, student creation, PASS/FAIL logic, JSON load/save, search, and filter functions |
| `Task 13/cli.py` | Interactive console menu (Add, View All, Search/Filter, Exit) and formatted table/card display |
| `Task 13/tests/test_student_manager.py` | Automated `pytest` suite covering all features, edge cases, and CLI workflows |
| `Task 13/README.md` | Usage, design summary, and verified test output documentation |

*(Tasks 1–12 and other repository folders will not be modified.)*

---

## 4. Step-by-Step Implementation Plan

1. **Step 1 – Implement Data Validation & Core Model (`student_manager.py`):**
   - Implement `validate_student_input()`, `calculate_total_and_average()`, `determine_status()`, `create_student_record()`, and `add_student()`.
2. **Step 2 – Implement JSON Storage (`student_manager.py`):**
   - Implement `load_students(filepath)` (handling missing file -> `[]` and malformed JSON cleanly) and `save_students(filepath, records)`.
3. **Step 3 – Implement Search & Filters (`student_manager.py`):**
   - Implement `search_students()`, `filter_by_department()`, `filter_by_status()`, and combined `query_students()`.
4. **Step 4 – Build CLI Interface (`cli.py`):**
   - Implement input prompts (`get_non_empty_text`, `get_valid_mark`), formatted display helpers (`format_students`), and menu loop (`main()`).
5. **Step 5 – Write & Run Automated Tests (`tests/test_student_manager.py`):**
   - Test every unit function, edge case, exception, JSON round-trip, and CLI menu flow using `tmp_path` and `monkeypatch`/`capsys`.
6. **Step 6 – Document & Verify (`README.md`):**
   - Run full `pytest -v` and live CLI smoke checks, then document usage and verified results in `Task 13/README.md`.

---

## 5. Testing Strategy & Edge Cases

### How Each Feature Will Be Tested
- **Add & Validation:** Test valid student creation, duplicate register number (case-insensitive, e.g., `"reg101"` vs. `"REG101"`), empty/whitespace strings, non-integer/boolean marks (`True`, `85.5`, `"abc"`), negative marks (`-1`), and marks `> 100` (`101`).
- **PASS/FAIL & Calculations:** Test boundary `[35, 35, 35]` -> `PASS`, single low mark `[95, 34, 95]` -> `FAIL`, `[0, 0, 0]` -> `FAIL`, and `[100, 100, 100]` -> `PASS`.
- **Search & Filters:** Test partial name match, register number match, case-insensitivity, no-match empty list `[]`, department mismatch, invalid status filter raising `ValueError`, and combined `search + department + status`.
- **Storage & CLI:** Test loading from a non-existent JSON file (`[]`), saving and reloading records via `tmp_path`, empty list formatting, and end-to-end CLI menu choices.

### Edge Cases Considered
- Whitespace-only strings (`"   "`) rejected for `name`, `register_number`, and `department`.
- Python `bool` is a subclass of `int` (`isinstance(True, int)` is `True`), so validation explicitly rejects `bool` marks (`isinstance(mark, bool)`).
- Duplicate register numbers detected case-insensitively (`"cs101"` == `"CS101"`).
- Search/filter queries with leading/trailing spaces trimmed cleanly; empty dataset returns `[]` rather than crashing.
- Filtering never mutates the caller's original list or stored records.
