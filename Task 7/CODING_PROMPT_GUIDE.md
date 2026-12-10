# Coding Prompt Guide (`CODING_PROMPT_GUIDE.md`)

**Task:** Task 7 – Write Good Coding Prompts  
**Audience:** Beginners learning how to collaborate effectively with AI coding assistants (such as GitHub Copilot Chat)

Good prompts save time, reduce bugs, and stop AI tools from guessing what you want. Below are **10 practical prompt patterns**, each with a weak **BEFORE** prompt, a clear **AFTER** prompt, why it works better, and a realistic Python example.

---

## Table of Contents

| # | Pattern Name | Main Purpose |
|---|---|---|
| 1 | [Give Context](#1-give-context) | Share project language, file structure, and existing data format |
| 2 | [Define the Goal](#2-define-the-goal) | State the exact problem to solve instead of a vague wish |
| 3 | [Specify Inputs and Outputs](#3-specify-inputs-and-outputs) | Nail down types, formats, edge cases, and return values |
| 4 | [Set Constraints](#4-set-constraints) | Control libraries, Python version, style, and disallowed shortcuts |
| 5 | [Limit the Scope](#5-limit-the-scope) | Prevent AI from rewriting unrelated files or working code |
| 6 | [Ask for Step-by-Step Implementation](#6-ask-for-step-by-step-implementation) | Break larger features into small, reviewable steps |
| 7 | [Request Examples](#7-request-examples) | Show sample inputs and outputs to remove ambiguity |
| 8 | [Ask for Tests](#8-ask-for-tests) | Generate `pytest` checks for normal, boundary, and error cases |
| 9 | [Ask for Explanations](#9-ask-for-explanations) | Understand unfamiliar code before pasting it into your project |
| 10 | [Ask AI to Review Its Code](#10-ask-ai-to-review-its-code) | Catch hidden bugs, missing checks, and edge cases early |

---

## 1. Give Context

### Explanation
AI cannot read your mind or see how the rest of your program stores data unless you tell it. Giving context—such as the programming language, data structure, and where the function lives—helps the AI write code that actually fits your project.

### Weak Prompt (BEFORE)
```text
Write a filter function for my expenses app.
```

### Improved Prompt (AFTER)
```text
I am building a Python 3 CLI expense tracker in `expenses.py`.
Each expense is stored as a dictionary inside a list, like:
`{"title": "Lunch", "amount": 120.0, "category": "Food"}`.
Write a function `filter_by_category(expenses, category)` that returns
a new list of matching expenses (case-insensitive).
```

### Why the Improved Prompt Is Better
- Tells the AI the exact language (`Python 3`), file (`expenses.py`), and dictionary keys (`title`, `amount`, `category`).
- Prevents the AI from inventing classes, SQL queries, or mismatched key names like `cost` instead of `amount`.

### Practical Python Example
```python
def filter_by_category(expenses: list[dict], category: str) -> list[dict]:
    target = category.strip().lower()
    return [item for item in expenses if item["category"].lower() == target]
```

---

## 2. Define the Goal

### Explanation
Vague prompts like *"fix my text"* or *"clean numbers"* produce generic guesses. Defining the exact outcome tells the AI what "done" looks like.

### Weak Prompt (BEFORE)
```text
Clean phone numbers in Python.
```

### Improved Prompt (AFTER)
```text
Write a Python function `clean_phone(raw_number)` whose goal is to take a
user-entered phone string that may contain spaces, hyphens, or parentheses
and return a 10-digit string with only numbers. If the cleaned string does
not have exactly 10 digits, raise a `ValueError`.
```

### Why the Improved Prompt Is Better
- Replaces a broad topic (*"clean phone numbers"*) with one concrete goal: strip formatting and validate a 10-digit length.
- Clearly specifies what happens when the input is invalid (`ValueError`).

### Practical Python Example
```python
def clean_phone(raw_number: str) -> str:
    digits = "".join(ch for ch in raw_number if ch.isdigit())
    if len(digits) != 10:
        raise ValueError("Phone number must contain exactly 10 digits.")
    return digits
```

---

## 3. Specify Inputs and Outputs

### Explanation
Saying what goes into a function and what must come back (types, rounding, error values) removes guesswork and prevents type mismatches later.

### Weak Prompt (BEFORE)
```text
Make an electricity bill calculator in Python.
```

### Improved Prompt (AFTER)
```text
Write a Python function `calculate_bill(units: int) -> float`:
- Input: `units` (non-negative integer of kWh used).
- Output: total bill as a `float` rounded to 2 decimal places:
  - First 100 units: ₹0.00 per unit
  - Next 100 units (101–200): ₹3.50 per unit
  - Above 200 units: ₹5.00 per unit
- If `units < 0`, raise `ValueError("Units cannot be negative")`.
```

### Why the Improved Prompt Is Better
- Locks down the parameter type (`int`), return type (`float`), exact slab rates, rounding (`2` decimal places), and negative-input handling.
- Without these details, the AI would invent random rates and print text instead of returning a `float`.

### Practical Python Example
```python
def calculate_bill(units: int) -> float:
    if units < 0:
        raise ValueError("Units cannot be negative")
    if units <= 100:
        total = 0.0
    elif units <= 200:
        total = (units - 100) * 3.50
    else:
        total = (100 * 3.50) + ((units - 200) * 5.00)
    return round(total, 2)
```

---

## 4. Set Constraints

### Explanation
Constraints tell the AI what rules it must follow—such as using only Python's standard library, keeping code beginner-friendly, or avoiding certain constructs.

### Weak Prompt (BEFORE)
```text
Write a password checker in Python.
```

### Improved Prompt (AFTER)
```text
Write a Python function `check_password(password: str) -> tuple[bool, list[str]]`
with these constraints:
- Use only Python built-ins (no external libraries and no `re` regex module).
- Check 3 rules: at least 8 characters, at least 1 digit, and at least 1 uppercase letter.
- Return `(True, [])` if valid, or `(False, reasons)` listing every failed rule.
```

### Why the Improved Prompt Is Better
- Stops the AI from importing third-party packages or generating a dense regular expression that a beginner cannot easily read.
- Guarantees a predictable return tuple `(bool, list[str])`.

### Practical Python Example
```python
def check_password(password: str) -> tuple[bool, list[str]]:
    errors = []
    if len(password) < 8:
        errors.append("Must be at least 8 characters long.")
    if not any(ch.isdigit() for ch in password):
        errors.append("Must include at least one digit.")
    if not any(ch.isupper() for ch in password):
        errors.append("Must include at least one uppercase letter.")
    return (len(errors) == 0, errors)
```

---

## 5. Limit the Scope

### Explanation
When debugging or editing existing code, AI sometimes rewrites your entire file, renames variables, or changes unrelated logic. Limiting the scope keeps changes small, safe, and easy to review.

### Weak Prompt (BEFORE)
```text
Here is my attendance script. Make it better and fix the date bug.
```

### Improved Prompt (AFTER)
```text
In `attendance.py`, fix only the `parse_date(date_text)` function so it
accepts `"DD-MM-YYYY"` format instead of `"MM-DD-YYYY"`.
Do not rename functions, do not change `mark_attendance()`, and do not
refactor unrelated parts of the file.
```

### Why the Improved Prompt Is Better
- Pinpoints the exact function (`parse_date`) and exact bug (`DD-MM-YYYY` vs. `MM-DD-YYYY`).
- Explicitly protects working functions like `mark_attendance()` from accidental changes.

### Practical Python Example
```python
from datetime import datetime


def parse_date(date_text: str) -> datetime:
    # Scoped fix: changed "%m-%d-%Y" -> "%d-%m-%Y" only
    return datetime.strptime(date_text.strip(), "%d-%m-%Y")
```

---

## 6. Ask for Step-by-Step Implementation

### Explanation
Asking for a big program in one shot often produces long, hard-to-debug code. Asking the AI to build step by step lets you understand, test, and approve each piece before moving on.

### Weak Prompt (BEFORE)
```text
Build a complete task manager app with saving, loading, adding, and deleting.
```

### Improved Prompt (AFTER)
```text
Help me build a simple Python CLI To-Do list in 3 small steps.
Step 1 only: write `load_tasks(filepath)` and `save_tasks(filepath, tasks)`
using Python's `json` module. Handle `FileNotFoundError` in `load_tasks`
by returning an empty list `[]`. Wait for me to test Step 1 before
writing the CLI menu.
```

### Why the Improved Prompt Is Better
- Keeps the first change focused on file persistence (`load_tasks` and `save_tasks`).
- Lets you test JSON reading/writing right away instead of troubleshooting 100+ lines at once.

### Practical Python Example
```python
import json
from pathlib import Path


def load_tasks(filepath: str) -> list[str]:
    path = Path(filepath)
    if not path.exists():
        return []
    return json.loads(path.read_text(encoding="utf-8"))


def save_tasks(filepath: str, tasks: list[str]) -> None:
    Path(filepath).write_text(json.dumps(tasks, indent=2), encoding="utf-8")
```

---

## 7. Request Examples

### Explanation
When sorting, formatting, or parsing rules could be interpreted in more than one way, providing 1–2 concrete input/output examples in your prompt shows the exact behavior you expect.

### Weak Prompt (BEFORE)
```text
Sort a list of student scores in Python.
```

### Improved Prompt (AFTER)
```text
Write a Python function `rank_students(records)` where each record is
`(name, score)`. Sort by highest score first, and if two students tie,
sort alphabetically by name (ascending).

Example:
Input: `[("Ravi", 85), ("Anu", 92), ("Deepa", 92)]`
Output: `[("Anu", 92), ("Deepa", 92), ("Ravi", 85)]`
```

### Why the Improved Prompt Is Better
- Without the tie-breaker example, the AI might keep insertion order or sort tied names in reverse when using `reverse=True`.
- The example immediately reveals that score is descending (`-item[1]`) while name is ascending (`item[0]`).

### Practical Python Example
```python
def rank_students(records: list[tuple[str, int]]) -> list[tuple[str, int]]:
    return sorted(records, key=lambda item: (-item[1], item[0]))
```

---

## 8. Ask for Tests

### Explanation
Asking AI for `pytest` tests right alongside (or before) writing code forces clear thinking about edge cases like zero, negative numbers, and invalid types.

### Weak Prompt (BEFORE)
```text
Test my discount function.
```

### Improved Prompt (AFTER)
```text
Write `pytest` unit tests for `apply_discount(price: float, percent: float) -> float`:
- Normal case: `apply_discount(200, 10) == 180.0`
- Boundary cases: `0%` discount (no change) and `100%` discount (`0.0`)
- Error cases: `percent < 0` or `percent > 100` or `price < 0` must raise `ValueError`
Use clear test names and `pytest.raises(ValueError)`.
```

### Why the Improved Prompt Is Better
- Names the exact testing framework (`pytest`) and specifies normal, boundary, and exception cases.
- Produces runnable assertions instead of vague `print()` statements.

### Practical Python Example
```python
import pytest


def apply_discount(price: float, percent: float) -> float:
    if price < 0 or not (0 <= percent <= 100):
        raise ValueError("Invalid price or discount percentage")
    return round(price * (1 - percent / 100), 2)


def test_apply_discount_normal():
    assert apply_discount(200, 10) == 180.0


def test_apply_discount_boundaries():
    assert apply_discount(200, 0) == 200.0
    assert apply_discount(200, 100) == 0.0


def test_apply_discount_invalid_raises():
    with pytest.raises(ValueError):
        apply_discount(200, 120)
```

---

## 9. Ask for Explanations

### Explanation
Never keep code in your project if you do not understand how it works. Asking the AI to explain unfamiliar syntax line by line in plain English helps you learn and spot mistakes yourself.

### Weak Prompt (BEFORE)
```text
Explain this code.
```

### Improved Prompt (AFTER)
```text
Explain these 4 lines of Python in simple beginner-friendly English.
Describe what `enumerate(..., start=1)` does, why `line.strip()` is used,
and trace what happens on an example input list `["  apple ", "banana"]`:

for idx, line in enumerate(items, start=1):
    cleaned = line.strip()
    if cleaned:
        print(f"{idx}. {cleaned}")
```

### Why the Improved Prompt Is Better
- Specifies the reading level (*"beginner-friendly English"*), names the exact constructs you want clarified (`enumerate`, `strip`), and asks for a concrete trace.
- Avoids overly technical jargon.

### Practical Python Example
```python
items = ["  apple ", "", "banana"]
for idx, line in enumerate(items, start=1):
    cleaned = line.strip()
    if cleaned:
        print(f"{idx}. {cleaned}")
# Prints:
# 1. apple
# 3. banana  (note: index 2 was empty after strip() so it was skipped)
```

---

## 10. Ask AI to Review Its Code

### Explanation
Even well-prompted AI code can miss edge cases such as empty files, division by zero, or bad file paths. Asking the AI to review its own code for flaws turns it into a second pair of eyes before you test and ship.

### Weak Prompt (BEFORE)
```text
Is this code good?
```

### Improved Prompt (AFTER)
```text
Review the Python function below for bugs and missing edge cases, specifically:
empty file, `FileNotFoundError`, blank lines, and non-numeric values.
List each bug clearly and show the fixed function:

def average_from_file(filepath):
    lines = open(filepath).read().splitlines()
    nums = [float(x) for x in lines]
    return sum(nums) / len(nums)
```

### Why the Improved Prompt Is Better
- Directs the AI to check real failure modes (`ZeroDivisionError` on empty files, unclosed file handles, blank lines, and invalid strings) instead of giving a generic *"Looks good!"* reply.

### Practical Python Example
```python
from pathlib import Path


def average_from_file(filepath: str) -> float:
    path = Path(filepath)
    if not path.exists():
        raise FileNotFoundError(f"File not found: {filepath}")

    nums = []
    for raw in path.read_text(encoding="utf-8").splitlines():
        text = raw.strip()
        if text:
            nums.append(float(text))

    if not nums:
        raise ValueError("File contains no numeric values.")
    return sum(nums) / len(nums)
```
