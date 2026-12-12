# Final Test Report (`TEST_REPORT.md`)

**Python Version:** `Python 3.13.1`  
**Databases Tested:** `college.db` and an isolated temporary fresh database (`fresh_college.db`, deleted after testing)  
**Scripts Tested:** [`database.py`](database.py) and [`run_queries.py`](run_queries.py)

---

## 1. Fresh Setup & Database Idempotency Tests

| Test Case | Command / Call | Actual Observed Output | Status |
|---|---|---|---|
| Fresh database creation (`setup_database(fresh_db)`) | Clean temporary directory DB creation + `verify_phase2_data(fresh_db)` | Created `departments: 3`, `students: 7` (IDs `1`–`7`), `courses: 4`, `enrollments: 12`; `IT102 Priya N` has `0` enrollments | **PASS** |
| Fresh database re-run idempotency | Re-ran `setup_database(fresh_db)` + `verify_phase2_data(fresh_db)` | Row counts remained `departments: 3`, `students: 7`, `courses: 4`, `enrollments: 12` (zero duplicates) | **PASS** |
| All 10 queries on fresh database | `run_queries.run_all_queries(fresh_db)` | All 10 queries executed cleanly with matching counts, joins, `NULL` for `IT102 Priya N`, averages, and `IT` (`88.0`) top department | **PASS** |
| Existing `college.db` repeated execution | `python -B "E:\ai\Task 15\database.py"` executed twice back-to-back | Both runs printed identical counts: `departments: 3`, `students: 7`, `courses: 4`, `enrollments: 12` | **PASS** |

---

## 2. All 10 SQL Queries Execution Summary (`college.db`)

**Command executed:**

```powershell
python -B "E:\ai\Task 15\run_queries.py"
```

| Query # | Description | Actual Key Result | Status |
|---|---|---|---|
| Query 1 | Display all students | `7` students (`CS101`–`IT102`) | **PASS** |
| Query 2 | Filter students by department (`CSE`) | `3` students (`CS101`, `CS102`, `CS103`) | **PASS** |
| Query 3 | Search students by name keyword (`'ra'`) | `2` students (`Ravi K`, `Vikram P`) | **PASS** |
| Query 4 | Count students in each department | `CSE: 3`, `ECE: 2`, `IT: 2` | **PASS** |
| Query 5 | INNER JOIN students with departments | `7` joined student-department rows | **PASS** |
| Query 6 | LEFT JOIN students with enrollments | `13` rows (includes `IT102 Priya N` with `NULL`) | **PASS** |
| Query 7 | Count students enrolled in each course | `CS201: 3`, `CS202: 4`, `EC201: 2`, `IT201: 3` | **PASS** |
| Query 8 | Average marks per course | `CS201: 75.0`, `CS202: 70.0`, `EC201: 79.0`, `IT201: 83.67` | **PASS** |
| Query 9 | Students with average marks > `75.0` | `Ananya R (90.0)`, `Deepa V (88.0)`, `Vikram P (88.0)` | **PASS** |
| Query 10 | Department with highest average marks | `IT` (`Information Technology`, `2` enrollments, `88.0`) | **PASS** |

---

## 3. Error Handling, Input Validation & Project Hygiene Tests

| Test Case | Input / Call | Actual Observed Output | Status |
|---|---|---|---|
| Invalid SQL table | `run_safe_custom_sql(conn, 'SELECT * FROM no_such_table;')` | `SQL error: no such table: no_such_table` | **PASS** |
| Invalid SQL syntax | `run_safe_custom_sql(conn, 'SELECT FROM;')` | `SQL error: near "FROM": syntax error` | **PASS** |
| Empty search input | `search_students_by_name(conn, '   ')` | `Invalid search input: please provide a non-empty keyword.` | **PASS** |
| Wildcard `%` search | `search_students_by_name(conn, '%')` | `No students matched '%'.` | **PASS** |
| No-match search | `search_students_by_name(conn, 'zzz')` | `No students matched 'zzz'.` | **PASS** |
| Missing DB connection | `get_readonly_connection(.../definitely_missing_12345.db)` | `FileNotFoundError Database not found at ...\definitely_missing_12345.db. Run 'python database.py' first.` | **PASS** |
| Read-only data safety | Checked table counts after running all queries | `departments: 3`, `students: 7`, `courses: 4`, `enrollments: 12` | **PASS** |
| Secrets & cache hygiene scan | `Select-String` (`api_key\|secret\|password\|token\|sk-`) + `Get-ChildItem -Recurse -Force` | Zero secret matches; zero `__pycache__/`, `.pytest_cache/`, `.venv/`, or backup `.db` files | **PASS** |
