Definition of Done: Build, seed, and verify a four-table SQLite college database and execute 10 manually verified SQL queries (from basic `SELECT` to `JOIN`, `GROUP BY`, and `HAVING`) in Python with friendly error handling and zero external dependencies.

# Task 15: AI for SQL

## 1. Project Overview

This project builds a relational **College Database** using **Python** and **SQLite** to practice writing, executing, and manually verifying SQL queries assisted by AI. Rather than trusting AI-generated SQL blindly, every query is executed against a small, controlled sample dataset, compared against independent hand calculations, checked for SQLite edge cases, and documented clearly.

### Files Included

| File | Purpose |
|---|---|
| [`create_database.sql`](create_database.sql) | DDL statements creating the four normalized tables and constraints |
| [`sample_data.sql`](sample_data.sql) | Idempotent `INSERT OR IGNORE` sample data (`3` departments, `7` students, `4` courses, `12` enrollments) |
| [`database.py`](database.py) | Enables foreign keys, creates tables, loads sample data safely without duplicates, and prints verification counts |
| [`queries.sql`](queries.sql) | Standalone reference file containing all 10 SQL queries |
| [`run_queries.py`](run_queries.py) | Opens `college.db` in read-only mode (`?mode=ro`), runs all 10 parameterized queries, formats tables, and handles invalid SQL/inputs safely |
| [`college.db`](college.db) | Local SQLite database populated by `database.py` |
| [`requirements.txt`](requirements.txt) | Notes that only Python standard-library modules (`sqlite3`, `pathlib`) are required |
| [`AI_QUERY_EXPLANATIONS.md`](AI_QUERY_EXPLANATIONS.md) | Beginner-friendly explanation of all 10 SQL queries |
| [`MANUAL_VERIFICATION.md`](MANUAL_VERIFICATION.md) | Independent hand calculations compared against actual query outputs |
| [`CORRECTIONS.md`](CORRECTIONS.md) | Review findings, `LIKE` wildcard escaping fix (`ESCAPE '\'`), join-path analysis, and read-only safety notes |
| [`TEST_REPORT.md`](TEST_REPORT.md) | Actual test commands, fresh-setup results, query summary, error handling tests, and cleanup verification |
| [`.gitignore`](.gitignore) | Excludes Python caches, virtual environments, and SQLite journal files |

---

## 2. Four-Table Database Schema

Defined in [`create_database.sql`](create_database.sql) with `PRAGMA foreign_keys = ON` enforced in [`database.py`](database.py):

| Table | Columns & Constraints | Purpose |
|---|---|---|
| `departments` | `id` (`INTEGER PRIMARY KEY AUTOINCREMENT`), `code` (`TEXT UNIQUE NOT NULL`), `name` (`TEXT UNIQUE NOT NULL`) | Academic departments (`CSE`, `ECE`, `IT`) |
| `students` | `id` (`INTEGER PRIMARY KEY AUTOINCREMENT`), `register_number` (`TEXT UNIQUE NOT NULL`), `name` (`TEXT NOT NULL`), `department_id` (`INTEGER NOT NULL`, `FOREIGN KEY -> departments(id)`) | Student profiles (`7` students, including `IT102 Priya N` with `0` enrollments) |
| `courses` | `id` (`INTEGER PRIMARY KEY AUTOINCREMENT`), `course_code` (`TEXT UNIQUE NOT NULL`), `title` (`TEXT NOT NULL`), `department_id` (`INTEGER NOT NULL`, `FOREIGN KEY -> departments(id)`) | Available courses (`CS201`, `CS202`, `EC201`, `IT201`) |
| `enrollments` | `id` (`INTEGER PRIMARY KEY AUTOINCREMENT`), `student_id` (`INTEGER NOT NULL`), `course_id` (`INTEGER NOT NULL`), `marks` (`INTEGER NOT NULL CHECK (marks >= 0 AND marks <= 100)`), `UNIQUE (student_id, course_id)`, `FOREIGN KEY -> students(id)`, `FOREIGN KEY -> courses(id)` | Student-course enrollments and marks (`12` records) |

---

## 3. All 10 SQL Query Topics

1. **Display all students** — Basic `SELECT` and `ORDER BY` on `students`.
2. **Filter students by department** — `INNER JOIN` with `departments` and case-insensitive `WHERE LOWER(d.code) = LOWER(?)`.
3. **Search students by name keyword** — Case-insensitive `LIKE` pattern matching with `ESCAPE '\'` so `%` and `_` are treated literally.
4. **Count students in each department** — `LEFT JOIN` + `GROUP BY` + `COUNT(s.id)` so departments with zero students would still appear as `0`.
5. **INNER JOIN students with departments** — Combine student records with their department code and full department name.
6. **LEFT JOIN students with enrollments** — Preserve students who have zero enrollments (`IT102 Priya N` appears with `NULL` course and marks).
7. **Count students enrolled in each course** — `LEFT JOIN` + `GROUP BY` + `COUNT(e.student_id)`.
8. **Calculate average marks for each course** — `LEFT JOIN` + `ROUND(AVG(e.marks), 2)` grouped by course.
9. **Students with average marks above a threshold** — `GROUP BY` + `HAVING AVG(e.marks) > ?` (`> 75.0`).
10. **Department with the highest average student marks** — Multi-table `INNER JOIN` (`departments -> students -> enrollments`), `GROUP BY`, `ROUND(AVG(e.marks), 2)`, `ORDER BY average_marks DESC LIMIT 1`.

Detailed explanations are in [`AI_QUERY_EXPLANATIONS.md`](AI_QUERY_EXPLANATIONS.md) and step-by-step math checks are in [`MANUAL_VERIFICATION.md`](MANUAL_VERIFICATION.md).

---

## 4. Technologies Used

- **Python 3** (verified on `Python 3.13.1`)
- **SQLite** via Python's built-in `sqlite3` standard-library module
- **pathlib** (Python standard library) for portable file paths

Because `sqlite3` and `pathlib` ship with Python, no third-party packages are needed (see [`requirements.txt`](requirements.txt)).

---

## 5. Installation and Setup Instructions

1. Ensure **Python 3** is installed on Windows:
   ```powershell
   python --version
   ```
2. Navigate to the `Task 15` folder:
   ```powershell
   cd "E:\ai\Task 15"
   ```
3. *(Optional)* Inspect [`requirements.txt`](requirements.txt) to confirm zero external pip packages are required. No virtual environment or `pip install` step is needed.

---

## 6. Copy-Paste Windows Commands

### Create or Verify the Database

```powershell
cd "E:\ai\Task 15"
python database.py
```

Running `python database.py` more than once is safe: `CREATE TABLE IF NOT EXISTS` and `INSERT OR IGNORE` prevent duplicate rows (`departments: 3`, `students: 7`, `courses: 4`, `enrollments: 12`).

### Execute All 10 SQL Queries

```powershell
cd "E:\ai\Task 15"
python run_queries.py
```

`run_queries.py` opens `college.db` using SQLite read-only URI mode (`?mode=ro`), runs all 10 parameterized queries (`department_code="CSE"`, `name_keyword="ra"`, `min_average=75.0`), formats columns neatly, and guarantees no rows are altered during query execution.

*(Tip: Use `python -B database.py` or `python -B run_queries.py` if you want to run Python without writing `__pycache__` bytecode folders.)*

---

## 7. Actual Test Results

All checks passed on `Python 3.13.1` (full details in [`TEST_REPORT.md`](TEST_REPORT.md)):

- **Fresh database creation & idempotency:** Verified in an isolated temporary directory (`fresh_college.db`, deleted after testing) across two consecutive runs — created `departments: 3`, `students: 7`, `courses: 4`, `enrollments: 12` with zero duplicates.
- **Repeated runs on `college.db`:** Back-to-back runs of `python -B "E:\ai\Task 15\database.py"` maintained exact row counts (`3`, `7`, `4`, `12`).
- **All 10 SQL queries (`run_queries.py`):** **10/10 PASS**, matching [`MANUAL_VERIFICATION.md`](MANUAL_VERIFICATION.md):
  - Query 6 (`LEFT JOIN`) returned `13` rows and included `IT102 Priya N` with `NULL` marks/course.
  - Query 8 (`AVG` per course) returned `CS201: 75.0`, `CS202: 70.0`, `EC201: 79.0`, `IT201: 83.67`.
  - Query 9 (`HAVING AVG(marks) > 75.0`) returned `CS101 Ananya R (90.0)`, `EC102 Deepa V (88.0)`, and `IT101 Vikram P (88.0)`.
  - Query 10 returned `IT` (`Information Technology`, `2` enrollments, `88.0`).
- **Error & invalid input handling:**
  - Missing table (`SELECT * FROM no_such_table;`) -> `SQL error: no such table: no_such_table`
  - Syntax error (`SELECT FROM;`) -> `SQL error: near "FROM": syntax error`
  - Blank search (`'   '`) -> `Invalid search input: please provide a non-empty keyword.`
  - Literal wildcard search (`'%'`) -> `No students matched '%'.`
  - Unmatched search (`'zzz'`) -> `No students matched 'zzz'.`
  - Missing database file -> raised `FileNotFoundError` with clear guidance (`Run 'python database.py' first.`).
- **Cleanup & security check:** Zero secrets/credentials found; zero `__pycache__/`, `.pytest_cache/`, `.venv/`, or backup `.db` files left in `E:\ai\Task 15`.

---

## 8. AI Usage and Human Review

AI was used to draft the initial table schema, sample seed rows, 10 SQL queries, and Python runner structure. Every generated artifact underwent manual human review:

1. **Manual Math Verification ([`MANUAL_VERIFICATION.md`](MANUAL_VERIFICATION.md)):** Independently calculated every group count, `LEFT JOIN` null row, course average, student average, and department average by hand from `sample_data.sql` before trusting query output.
2. **Wildcard Escaping Fix ([`CORRECTIONS.md`](CORRECTIONS.md)):** Review caught that Query 3 inside `run_all_queries()` did not escape `%` and `_` in `LIKE`, unlike `search_students_by_name()`. Added `ESCAPE '\'` and backslash-escaping so literal `%` does not behave as a wildcard matching all rows.
3. **Join Path & Tie Review:** Verified that Query 10 joins `departments -> students -> enrollments` (student department average: `IT = 88.0`) rather than `departments -> courses -> enrollments` (course department average: `IT = 83.67`), and documented that `LIMIT 1` assumes no tie for first place.
4. **Read-Only Safety:** Verified `get_readonly_connection()` uses `?mode=ro` so read queries cannot accidentally mutate data.

---

## 9. What I Learned

- **Foreign keys are off by default in SQLite** unless explicitly enabled per connection with `PRAGMA foreign_keys = ON`.
- **`INNER JOIN` vs `LEFT JOIN` changes answers dramatically:** `INNER JOIN` drops students without enrollments (`IT102 Priya N`), whereas `LEFT JOIN` preserves them with `NULL` values and lets `COUNT(column)` count `0` accurately instead of `1` (`COUNT(*)`).
- **`WHERE` vs `HAVING`:** `WHERE` filters rows before grouping, while `HAVING` filters grouped aggregate results (such as `AVG(e.marks) > 75`).
- **Join paths matter in normalized schemas:** Joining through `students.department_id` vs `courses.department_id` answers two completely different business questions.
- **Parameterized queries + escaping `LIKE` wildcards** prevent SQL injection and unexpected pattern-matching bugs.
- **Idempotent scripts (`IF NOT EXISTS` + `INSERT OR IGNORE`)** let users re-run setup safely without duplicating records.
