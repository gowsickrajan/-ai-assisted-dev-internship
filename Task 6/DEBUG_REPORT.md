# Task 6 – Debug Report (`DEBUG_REPORT.md`)

**Internship:** Training Trains – AI-Assisted Development Internship  
**Task:** Task 6 – Debug with AI Properly  
**Language:** Python 3

---

## Bug 1 – Boundary Validation (`bug1_boundary_validation.py`)

### 1. Original Buggy Code (Inside `get_mark(subject_name)`)

```python
        if 0 < mark < 100:
            return mark

        print("Marks must be between 0 and 100. Please try again.")
```

### 2. Observed Incorrect Behavior (Before Fix)

Running `bug1_boundary_validation.py` with inputs `Asha`, `0`, `100`, `50`, `60`, `70` produced:

```text
Enter the student's name: Enter marks for Subject 1 (0-100): Marks must be between 0 and 100. Please try again.
Enter marks for Subject 1 (0-100): Marks must be between 0 and 100. Please try again.
Enter marks for Subject 1 (0-100): Enter marks for Subject 2 (0-100): Enter marks for Subject 3 (0-100): 
--- Student Marks ---
Student: Asha
Total marks: 180
Average marks: 60.00
Result: PASS
```

Both `0` and `100` were rejected with `"Marks must be between 0 and 100. Please try again."` because strict `<` excludes the endpoints.

### 3. Expected Behavior

`get_mark()` must accept all whole numbers from `0` to `100` **inclusive** (`0` and `100` accepted) while still rejecting negative numbers (like `-1`) and numbers above `100` (like `101`).

### 4. Prompt Given to AI

> *"In my Student Marks Calculator (`get_mark`), `if 0 < mark < 100:` rejects `0` and `100` with 'Marks must be between 0 and 100. Please try again.' Expected: accept whole numbers from `0` to `100` inclusive. Why does this happen and what are possible fixes?"*

### 5. AI Suggestions Recorded

1. **Suggestion 1A:** Replace strict `<` with inclusive `<=`: `if 0 <= mark <= 100:`.
2. **Suggestion 1B (incomplete alternative for review):** Change only the upper bound to `if 0 < mark <= 100:`.
3. **Suggestion 1C (unsafe alternative for review):** Remove the lower bound check: `if mark <= 100:`.

### 6. Review Summary

**Suggestion 1A (`if 0 <= mark <= 100:`) is correct.** Suggestions 1B and 1C are incorrect because 1B still rejects `0` and 1C allows negative marks. (See [AI_SUGGESTION_REVIEW.md](AI_SUGGESTION_REVIEW.md) for full details.)

### 7. Before & After Code

**Before:**
```python
        if 0 < mark < 100:
            return mark
```

**After (Final Correction in [`bug1_boundary_validation.py`](bug1_boundary_validation.py)):**
```python
        if 0 <= mark <= 100:
            return mark
```

### 8. Execution & Actual Verification Output (After Fix)

Executed `python "Task 6/bug1_boundary_validation.py"` with inputs `Asha`, `-1`, `0`, `101`, `100`, `50` (testing both invalid out-of-range values and both valid boundary values `0` and `100`):

```text
Enter the student's name: Enter marks for Subject 1 (0-100): Marks must be between 0 and 100. Please try again.
Enter marks for Subject 1 (0-100): Enter marks for Subject 2 (0-100): Marks must be between 0 and 100. Please try again.
Enter marks for Subject 2 (0-100): Enter marks for Subject 3 (0-100): 
--- Student Marks ---
Student: Asha
Total marks: 150
Average marks: 50.00
Result: FAIL
```

`-1` and `101` were rejected, `0` and `100` were accepted, and the program computed `Total marks: 150`, `Average marks: 50.00`, `Result: FAIL` (because Subject 1 was `0 < 35`).

---

## Bug 2 – Incorrect Pass Condition (`bug2_pass_condition.py`)

### 1. Original Buggy Code

```python
marks = [80, 30, 90]

if sum(marks) / 3 >= 35:
    print("PASS")
else:
    print("FAIL")
```

### 2. Observed Incorrect Behavior (Before Fix)

Running the buggy `bug2_pass_condition.py` printed:

```text
PASS
```

Why: `sum([80, 30, 90]) / 3` equals `200 / 3 = 66.67`, which is `>= 35`, so the program printed `PASS` even though the second subject mark (`30`) is below `35`.

### 3. Expected Behavior

Print `FAIL` if **any** subject mark is below `35`, and print `PASS` only when **every** subject mark is at least `35`. For `marks = [80, 30, 90]`, the expected output is `FAIL`.

### 4. Prompt Given to AI

> *"My code checks `if sum(marks) / 3 >= 35:` on `marks = [80, 30, 90]` and prints `PASS`, even though `30` is below `35`. Expected: print `FAIL` if any mark is below `35`. How should I fix this?"*

### 5. AI Suggestions Recorded

1. **Suggestion 2A:** Use `all()` with an emptiness guard: `if marks and all(mark >= 35 for mark in marks):`.
2. **Suggestion 2B:** Use `all(mark >= 35 for mark in marks):` without checking `if marks:`.
3. **Suggestion 2C (incorrect alternative for review):** Use `if any(mark >= 35 for mark in marks):`.

### 6. Review Summary

**Suggestion 2A (`if marks and all(mark >= 35 for mark in marks):`) is the best and safest fix.** Suggestion 2B works for non-empty lists like `[80, 30, 90]`, though `all([])` returns `True` on an empty list. Suggestion 2C is wrong because `any(...)` passes as long as a single subject is `>= 35`. (See [AI_SUGGESTION_REVIEW.md](AI_SUGGESTION_REVIEW.md).)

### 7. Before & After Code

**Before:**
```python
marks = [80, 30, 90]

if sum(marks) / 3 >= 35:
    print("PASS")
else:
    print("FAIL")
```

**After (Final Correction in [`bug2_pass_condition.py`](bug2_pass_condition.py)):**
```python
marks = [80, 30, 90]

if marks and all(mark >= 35 for mark in marks):
    print("PASS")
else:
    print("FAIL")
```

### 8. Execution & Actual Verification Output (After Fix)

Executed `python "Task 6/bug2_pass_condition.py"`:

```text
FAIL
```

---

## Bug 3 – Off-by-One Error (`bug3_off_by_one.py`)

### 1. Original Buggy Code

```python
for i in range(1, 5):
    print(i)
```

### 2. Observed Incorrect Behavior (Before Fix)

Running the buggy `bug3_off_by_one.py` printed:

```text
1
2
3
4
```

`5` was missing because `range(start, stop)` in Python excludes the `stop` value (`5`).

### 3. Expected Behavior

Print the numbers `1` through `5` **inclusive** (`1`, `2`, `3`, `4`, `5`), one per line.

### 4. Prompt Given to AI

> *"My loop `for i in range(1, 5): print(i)` prints `1` to `4` instead of `1` to `5` inclusive. Why does it stop at `4` and how do I fix it?"*

### 5. AI Suggestions Recorded

1. **Suggestion 3A:** Change the stop argument to `6`: `for i in range(1, 6):`.
2. **Suggestion 3B (incorrect alternative for review):** Change it to `for i in range(5):` or `for i in range(0, 5):`.

### 6. Review Summary

**Suggestion 3A (`for i in range(1, 6):`) is correct** because Python's `range(1, 6)` produces `1, 2, 3, 4, 5`. Suggestion 3B is incorrect because `range(5)` and `range(0, 5)` generate `0, 1, 2, 3, 4`. (See [AI_SUGGESTION_REVIEW.md](AI_SUGGESTION_REVIEW.md).)

### 7. Before & After Code

**Before:**
```python
for i in range(1, 5):
    print(i)
```

**After (Final Correction in [`bug3_off_by_one.py`](bug3_off_by_one.py)):**
```python
for i in range(1, 6):
    print(i)
```

### 8. Execution & Actual Verification Output (After Fix)

Executed `python "Task 6/bug3_off_by_one.py"`:

```text
1
2
3
4
5
```
