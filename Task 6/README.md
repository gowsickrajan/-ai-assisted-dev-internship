# Task 6 – Debug with AI Properly

**Internship:** Training Trains – AI-Assisted Development Internship  
**Task:** Task 6 – Debug with AI Properly  
**Language:** Python 3

---

## 1. Overview

In Task 6, three common Python bugs—a boundary validation bug, a flawed pass/fail condition, and an off-by-one loop error—were reproduced, analyzed with AI assistance, critically reviewed for edge cases, fixed, and verified by executing each script. Original files in `Task 3/` and `Task 5/` were left completely untouched.

---

## 2. Summary of Bugs Investigated & Fixed

| Bug | File | Original Buggy Code | Incorrect Behavior | Final Fix Applied | Verified Output |
|---|---|---|---|---|---|
| **Bug 1: Boundary Validation** | [`bug1_boundary_validation.py`](bug1_boundary_validation.py) | `if 0 < mark < 100:` | Rejected `0` and `100` | `if 0 <= mark <= 100:` | Accepts `0` and `100`; rejects `-1` and `101` |
| **Bug 2: Pass Condition** | [`bug2_pass_condition.py`](bug2_pass_condition.py) | `if sum(marks) / 3 >= 35:` | Printed `PASS` for `[80, 30, 90]` despite `30 < 35` | `if marks and all(mark >= 35 for mark in marks):` | Prints `FAIL` |
| **Bug 3: Off-by-One Loop** | [`bug3_off_by_one.py`](bug3_off_by_one.py) | `for i in range(1, 5):` | Printed `1` to `4` (skipped `5`) | `for i in range(1, 6):` | Prints `1`, `2`, `3`, `4`, `5` |

---

## 3. Project Folder Structure

```text
Task 6/
├── README.md                      # Task 6 overview (this file)
├── bug1_boundary_validation.py    # Corrected Student Marks Calculator (0 <= mark <= 100)
├── bug2_pass_condition.py         # Corrected per-subject pass/fail check
├── bug3_off_by_one.py             # Corrected range(1, 6) loop printing 1 to 5
├── DEBUG_REPORT.md                # Full before/after code, prompts, and actual outputs
└── AI_SUGGESTION_REVIEW.md        # Separate critical review of AI suggestions
```

---

## 4. How to Run the Corrected Programs

From `E:\ai`:

```powershell
python "Task 6/bug1_boundary_validation.py"
python "Task 6/bug2_pass_condition.py"
python "Task 6/bug3_off_by_one.py"
```

---

## 5. Documentation

- Full debugging steps & recorded terminal outputs: [`DEBUG_REPORT.md`](DEBUG_REPORT.md)
- Critical review of AI-generated suggestions: [`AI_SUGGESTION_REVIEW.md`](AI_SUGGESTION_REVIEW.md)
