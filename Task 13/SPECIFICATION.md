# Functional Specification (`SPECIFICATION.md`)

**Lesson / Task:** Lesson 13 – Build a Full Feature with an Agent  
**Project Folder:** `E:\ai\Task 13`  
**Application:** Student Management Application with Search and Filters (Python 3)

---

## 1. Overview

A Python 3 console application and modular backend for managing student academic records with JSON file persistence, strict input validation, search by name or register number, and composable filtering by department and `PASS`/`FAIL` status.

---

## 2. User Stories

1. **As an instructor or administrator**, I want to add a student record with their name, register number, department, and subject marks so that student records are validated and stored reliably.
2. **As a user**, I want to view all stored student records with their totals, averages, and `PASS`/`FAIL` status in a readable format.
3. **As a user**, I want to search for students by partial or full **name** or **register number** (case-insensitive) so I can quickly locate a student.
4. **As a user**, I want to filter students by **department** (e.g., `CSE`, `ECE`) so I can review one department at a time.
5. **As a user**, I want to filter students by **`PASS`** or **`FAIL`** status so I can quickly identify passing or at-risk students.
6. **As a user**, I want to combine search, department filter, and status filter together (for example, `"an"` + `CSE` + `PASS`) so I can narrow results precisely.

---

## 3. Feature Requirements

| ID | Requirement | Details |
|---|---|---|
| **FR-1** | Add Student Record | Accept `name`, `register_number`, `department`, and `marks` (`list[int]`). Reject missing/empty required fields, duplicate register numbers, non-integer marks (including booleans/decimals), and marks outside `0–100`. |
| **FR-2** | Display All Records | Display all records with register number, name, department, marks, total, average (2 decimals), and status; display a friendly message when no records exist. |
| **FR-3** | Pass/Fail Calculation | Status is `"PASS"` **only** when every mark in `marks` is `>= 35`; otherwise `"FAIL"`. |
| **FR-4** | Search | Match `search_term` (case-insensitive substring) against either `name` or `register_number`. |
| **FR-5** | Department Filter | Match `department` case-insensitively (`"CSE"` matches `"cse"`). |
| **FR-6** | Status Filter | Filter strictly by `"PASS"` or `"FAIL"` (case-insensitive input normalized to uppercase; invalid status values raise `ValueError`). |
| **FR-7** | Combined Search & Filters | Apply active search term, department filter, and status filter together using logical `AND` composition without mutating stored records. |
| **FR-8** | Persistence | Load and save student records cleanly using JSON (`utf-8`), treating a missing JSON file as an empty list `[]`. |
| **FR-9** | Automated Tests | Provide comprehensive `pytest` unit and CLI integration tests covering happy paths, edge cases, validation errors, and combined queries. |

---

## 4. Acceptance Criteria

- Adding a valid student persists the record and computes `total`, `average`, and `status` accurately.
- Adding a student with empty `name`, empty `register_number`, empty `department`, duplicate `register_number`, empty `marks`, mark `< 0`, mark `> 100`, or non-integer mark raises `ValueError` with a clear message and does not corrupt stored data.
- A student with marks `[95, 34, 95]` gets `"FAIL"` (even though average is `74.67`); a student with `[35, 35, 35]` gets `"PASS"`.
- Searching `"reg10"` or `"ananya"` finds matching records regardless of letter case.
- Filtering by department `"cse"` returns only CSE students; filtering by status `"fail"` returns only failing students.
- Calling combined `query_students(records, search_term=..., department=..., status=...)` returns only records satisfying **all** active criteria.
- All automated `pytest` tests pass cleanly using Python standard library + `pytest` (no unnecessary dependencies).
