# AI Query Explanations (`AI_QUERY_EXPLANATIONS.md`)

**Database:** `college.db` (`departments`, `students`, `courses`, `enrollments`)  
**SQL File:** [`queries.sql`](queries.sql)  
**Runner:** [`run_queries.py`](run_queries.py)

This guide explains each of the 10 SQL queries in simple English so beginners can understand both *what* each query returns and *why* each SQL keyword is used.

---

## Query 1: Display All Students
```sql
SELECT id, register_number, name, department_id
FROM students
ORDER BY id;
```
- **Purpose:** Lists every student stored in the `students` table.
- **SQL Concepts Used:**
  - `SELECT ... FROM students`: Chooses specific columns to display from `students`.
  - `ORDER BY id`: Sorts the output cleanly from lowest student `id` to highest.

---

## Query 2: Filter Students by Department
```sql
SELECT s.id, s.register_number, s.name, d.code AS department_code
FROM students s
INNER JOIN departments d ON s.department_id = d.id
WHERE LOWER(d.code) = LOWER(TRIM(?))
ORDER BY s.id;
```
- **Purpose:** Displays only students belonging to a chosen department (for example, `'CSE'`).
- **SQL Concepts Used:**
  - Table aliases (`s`, `d`): Short nicknames making queries easier to read.
  - `INNER JOIN`: Connects each student row to its matching department via `s.department_id = d.id`.
  - `WHERE LOWER(d.code) = LOWER(TRIM(?))`: Filters rows case-insensitively using a parameterized `?` placeholder in `run_queries.py` to prevent SQL injection.

---

## Query 3: Search Students by Name Keyword
```sql
SELECT id, register_number, name
FROM students
WHERE LOWER(name) LIKE '%' || LOWER(TRIM(?)) || '%' ESCAPE '\'
ORDER BY id;
```
- **Purpose:** Finds students whose names contain a given keyword (for example, `'ra'` matches `Ravi K` and `Vikram P`).
- **SQL Concepts Used:**
  - `LIKE '%...%'`: Matches any characters before or after the search keyword (`%` is a wildcard).
  - `||`: SQLite string concatenation operator joining `%` around the keyword.
  - `ESCAPE '\'`: Ensures literal `%` or `_` typed by a user cannot act as accidental wildcards.

---

## Query 4: Count Students in Each Department
```sql
SELECT d.code AS department_code, d.name AS department_name, COUNT(s.id) AS student_count
FROM departments d
LEFT JOIN students s ON d.id = s.department_id
GROUP BY d.id, d.code, d.name
ORDER BY d.code;
```
- **Purpose:** Counts how many students belong to each department (`CSE`, `ECE`, `IT`).
- **SQL Concepts Used:**
  - `LEFT JOIN`: Keeps all departments even if a department had `0` students.
  - `GROUP BY`: Combines rows sharing the same department so `COUNT(s.id)` counts students per department (`COUNT(s.id)` ignores `NULL`s if a department were empty).

---

## Query 5: INNER JOIN Students with Departments
```sql
SELECT s.register_number, s.name AS student_name, d.code AS department_code, d.name AS department_name
FROM students s
INNER JOIN departments d ON s.department_id = d.id
ORDER BY s.id;
```
- **Purpose:** Shows each student alongside their full department name instead of a numeric `department_id`.
- **SQL Concepts Used:**
  - `INNER JOIN`: Matches every student row to its parent `departments` row using the foreign key `s.department_id = d.id`.
  - `AS`: Renames output columns (`student_name`, `department_code`, `department_name`) for clarity.

---

## Query 6: LEFT JOIN Students with Enrollments (Including Zero Enrollments)
```sql
SELECT s.register_number, s.name AS student_name, c.course_code, c.title AS course_title, e.marks
FROM students s
LEFT JOIN enrollments e ON s.id = e.student_id
LEFT JOIN courses c ON e.course_id = c.id
ORDER BY s.id, c.course_code;
```
- **Purpose:** Displays all students and their enrolled courses/marks while **still keeping students who have zero enrollments** (like `Priya N`).
- **SQL Concepts Used:**
  - `LEFT JOIN`: Preserves every row from the left table (`students`) even when there is no matching row in `enrollments` or `courses`, filling missing right-side columns with `NULL`.

---

## Query 7: Count Students Enrolled in Each Course
```sql
SELECT c.course_code, c.title AS course_title, COUNT(e.student_id) AS enrolled_students
FROM courses c
LEFT JOIN enrollments e ON c.id = e.course_id
GROUP BY c.id, c.course_code, c.title
ORDER BY c.course_code;
```
- **Purpose:** Shows how many students are enrolled in each of the 4 courses (`CS201`, `CS202`, `EC201`, `IT201`).
- **SQL Concepts Used:**
  - `LEFT JOIN` + `GROUP BY`: Groups enrollments by course and counts `e.student_id` (returning `0` if a course had no enrollments).

---

## Query 8: Calculate Average Marks for Each Course
```sql
SELECT c.course_code, c.title AS course_title, ROUND(AVG(e.marks), 2) AS average_marks
FROM courses c
LEFT JOIN enrollments e ON c.id = e.course_id
GROUP BY c.id, c.course_code, c.title
ORDER BY c.course_code;
```
- **Purpose:** Computes the mean score obtained by students in each course.
- **SQL Concepts Used:**
  - `AVG(e.marks)`: Aggregate function that averages non-`NULL` marks in each course group.
  - `ROUND(..., 2)`: Rounds long decimals (such as `83.6666...` for `IT201`) to 2 decimal places (`83.67`).

---

## Query 9: Students Whose Average Marks Exceed a Threshold (`GROUP BY` & `HAVING`)
```sql
SELECT s.register_number, s.name AS student_name, ROUND(AVG(e.marks), 2) AS average_marks
FROM students s
INNER JOIN enrollments e ON s.id = e.student_id
GROUP BY s.id, s.register_number, s.name
HAVING AVG(e.marks) > ?
ORDER BY average_marks DESC, s.id;
```
- **Purpose:** Finds students whose overall average across their enrolled courses is strictly greater than a threshold (for example, `75.0`).
- **SQL Concepts Used:**
  - `GROUP BY` + `HAVING`: `WHERE` filters individual rows *before* grouping, whereas `HAVING` filters grouped aggregate values (`AVG(e.marks) > 75`) *after* `GROUP BY`.
  - `ORDER BY average_marks DESC`: Lists the top-scoring students first.

---

## Query 10: Department with Highest Average Student Marks
```sql
SELECT
    d.code AS department_code,
    d.name AS department_name,
    COUNT(e.id) AS total_enrollments,
    ROUND(AVG(e.marks), 2) AS average_marks
FROM departments d
INNER JOIN students s ON d.id = s.department_id
INNER JOIN enrollments e ON s.id = e.student_id
GROUP BY d.id, d.code, d.name
ORDER BY average_marks DESC
LIMIT 1;
```
- **Purpose:** Identifies which department's students achieved the highest average marks overall.
- **SQL Concepts Used:**
  - Multi-table `INNER JOIN`: Links `departments -> students -> enrollments` so marks are grouped by the **student's department** (even when a student takes a course offered by another department).
  - `GROUP BY`, `COUNT`, `AVG`, `ORDER BY ... DESC`, and `LIMIT 1`: Ranks department averages highest-first and picks the top row (`IT` with `88.0`).
