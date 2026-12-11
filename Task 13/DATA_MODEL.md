# Data Model & Validation Rules (`DATA_MODEL.md`)

**Task:** Lesson 13 – Build a Full Feature with an Agent  
**Storage Format:** JSON array of student dictionaries (`utf-8`)

---

## 1. Student Record Schema

Each student record is stored as a dictionary with the following fields:

| Field | Type | Required / Computed | Description |
|---|---|---|---|
| `name` | `str` | Required input | Student's full name (trimmed) |
| `register_number` | `str` | Required input | Unique student registration ID (trimmed, normalized uppercase) |
| `department` | `str` | Required input | Academic department code or name (trimmed, e.g., `"CSE"`, `"ECE"`) |
| `marks` | `list[int]` | Required input | Whole-number subject marks (`0` to `100` inclusive) |
| `total` | `int` | Computed | Sum of `marks` (`sum(marks)`) |
| `average` | `float` | Computed | Arithmetic mean rounded to 2 decimals (`round(total / len(marks), 2)`) |
| `status` | `str` | Computed | `"PASS"` if every mark `>= 35`, otherwise `"FAIL"` |

### Example Student Record (JSON)

```json
{
  "name": "Ananya R",
  "register_number": "CS202601",
  "department": "CSE",
  "marks": [85, 78, 92],
  "total": 255,
  "average": 85.0,
  "status": "PASS"
}
```

---

## 2. Validation Rules

| Field | Validation Rule | Error Raised on Failure |
|---|---|---|
| `name` | Must be `str`; trimmed length `2–60` characters; non-empty. | `ValueError` |
| `register_number` | Must be `str`; trimmed matches `^[A-Za-z0-9_-]{3,20}$`; normalized to uppercase; must be unique across existing records (case-insensitive). | `ValueError` |
| `department` | Must be `str`; trimmed length `2–30` characters; non-empty. | `ValueError` |
| `marks` | Must be a non-empty `list` (or `tuple` converted to `list`) of integers; each item must satisfy `isinstance(m, int) and not isinstance(m, bool) and 0 <= m <= 100`. | `ValueError` |
| `status` filter | When provided to filter functions (non-empty and not `"ALL"`), trimmed uppercase value must be `"PASS"` or `"FAIL"`. | `ValueError` |

---

## 3. Pass / Fail Business Rule

- **`PASS_THRESHOLD = 35`**
- A student receives `"PASS"` **only if** `all(mark >= 35 for mark in marks)` is `True`.
- If even a single subject mark is `< 35` (for example, `[95, 34, 95]`), `status` is `"FAIL"` regardless of the average score.
