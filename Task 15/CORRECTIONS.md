# SQL Review & Corrections Log (`CORRECTIONS.md`)

**Files Reviewed:** [`queries.sql`](queries.sql), [`run_queries.py`](run_queries.py)

---

## 1. Query Execution Errors Found

- **SQL execution errors across the 10 queries:** **None (`0` queries failed).** All 10 queries in `queries.sql` and `run_queries.py` matched the independently calculated expected outputs in [`MANUAL_VERIFICATION.md`](MANUAL_VERIFICATION.md).

---

## 2. Review Improvements & Subtle Edge Cases Caught

Even though all 10 queries returned the right answers on the sample dataset, code review caught two important SQL/Python edge cases that were corrected or documented:

### Improvement 1: Escaping SQL `LIKE` Wildcards in Query 3 (`run_queries.py`)
- **Initial implementation:** Query 3 inside `run_all_queries()` used `WHERE LOWER(name) LIKE '%' || LOWER(TRIM(?)) || '%'`, whereas `search_students_by_name()` already escaped `%` and `_` with `ESCAPE '\'`.
- **Why it mattered:** If a user searched for a literal `%` character, unescaped `LIKE` would treat `%` as a wildcard and match every student instead of returning `"No matching records found."`.
- **Fix applied:** Updated Query 3 inside `run_all_queries()` (`run_queries.py`, lines 121–128) to use `ESCAPE '\'` and escape `\`, `%`, and `_` in `name_keyword`. Verified that searching `'%'` returns `No students matched '%'.`

### Note on Query 10 Join Path & Tie Behavior
- **Join path check:** Joining `departments -> students -> enrollments` (used in `queries.sql` and `run_queries.py`) computes averages by the **student's department** (`IT = 88.0`, `ECE = 78.0`, `CSE = 72.0`). By contrast, joining `departments -> courses -> enrollments` would measure averages by *course department* (`IT = 83.67`, `ECE = 79.0`, `CSE = 72.14`) because students took courses outside their own department. Using `departments -> students -> enrollments` accurately answers *"highest average student marks"* per department.
- **Tie note:** `ORDER BY average_marks DESC LIMIT 1` works cleanly here because `IT` (`88.0`) is uniquely highest; if two departments ever tied for the top average, `LIMIT 1` would display only one of them unless filtered with a `MAX()` CTE/subquery.

### Note on Read-Only Protection (`run_queries.py`)
- Opened `college.db` with `sqlite3.connect(f"file:{path.as_posix()}?mode=ro", uri=True)` so query execution is strictly read-only at the SQLite driver level.
