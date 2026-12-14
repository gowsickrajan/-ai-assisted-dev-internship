# Test Execution Report (`TEST_REPORT.md`)

**Python Version:** `Python 3.13.1` (`python/student_marks.py`)  
**Node.js Version:** `v24.11.1` (`javascript/student_marks.js`)  
**Automated Test Runner:** [`tests/compare_results.py`](tests/compare_results.py)

---

## 1. Execution Commands Verified

```powershell
python --version
node --version
"Arun`n80`n75`n90" | python -B "E:\ai\Task 16\python\student_marks.py"
"Arun`n80`n75`n90" | node "E:\ai\Task 16\javascript\student_marks.js"
python -B "E:\ai\Task 16\tests\compare_results.py"
```

---

## 2. Detailed Comparison Results (All 14 Test Cases)

| # | Test Case Name | Input Values | Python Output & Exit Code | JavaScript Output & Exit Code | Comparison Result |
|---|---|---|---|---|---|
| 1 | Passing marks | `Arun`, `80`, `75`, `90` | Exit `0` — `Student: Arun \| Marks: 80.00, 75.00, 90.00 \| Total: 245.00 \| Average: 81.67 \| Result: PASS` | Exit `0` — `Student: Arun \| Marks: 80.00, 75.00, 90.00 \| Total: 245.00 \| Average: 81.67 \| Result: PASS` | **PASS (Identical)** |
| 2 | Failing marks | `Ravi`, `30`, `70`, `80` | Exit `0` — `Student: Ravi \| Marks: 30.00, 70.00, 80.00 \| Total: 180.00 \| Average: 60.00 \| Result: FAIL` | Exit `0` — `Student: Ravi \| Marks: 30.00, 70.00, 80.00 \| Total: 180.00 \| Average: 60.00 \| Result: FAIL` | **PASS (Identical)** |
| 3 | Minimum passing marks | `Meena`, `35`, `35`, `35` | Exit `0` — `Student: Meena \| Marks: 35.00, 35.00, 35.00 \| Total: 105.00 \| Average: 35.00 \| Result: PASS` | Exit `0` — `Student: Meena \| Marks: 35.00, 35.00, 35.00 \| Total: 105.00 \| Average: 35.00 \| Result: PASS` | **PASS (Identical)** |
| 4 | Zero marks | `Karthik`, `0`, `0`, `0` | Exit `0` — `Student: Karthik \| Marks: 0.00, 0.00, 0.00 \| Total: 0.00 \| Average: 0.00 \| Result: FAIL` | Exit `0` — `Student: Karthik \| Marks: 0.00, 0.00, 0.00 \| Total: 0.00 \| Average: 0.00 \| Result: FAIL` | **PASS (Identical)** |
| 5 | Maximum marks | `Divya`, `100`, `100`, `100` | Exit `0` — `Student: Divya \| Marks: 100.00, 100.00, 100.00 \| Total: 300.00 \| Average: 100.00 \| Result: PASS` | Exit `0` — `Student: Divya \| Marks: 100.00, 100.00, 100.00 \| Total: 300.00 \| Average: 100.00 \| Result: PASS` | **PASS (Identical)** |
| 6 | Negative mark | `Arun`, `-1`, `50`, `60` | Exit `1` — `Error: Marks for Subject 1 must be between 0 and 100.` | Exit `1` — `Error: Marks for Subject 1 must be between 0 and 100.` | **PASS (Identical)** |
| 7 | Above maximum | `Arun`, `101`, `50`, `60` | Exit `1` — `Error: Marks for Subject 1 must be between 0 and 100.` | Exit `1` — `Error: Marks for Subject 1 must be between 0 and 100.` | **PASS (Identical)** |
| 8 | Decimal marks | `Ananya`, `75.5`, `80.5`, `90.5` | Exit `0` — `Student: Ananya \| Marks: 75.50, 80.50, 90.50 \| Total: 246.50 \| Average: 82.17 \| Result: PASS` | Exit `0` — `Student: Ananya \| Marks: 75.50, 80.50, 90.50 \| Total: 246.50 \| Average: 82.17 \| Result: PASS` | **PASS (Identical)** |
| 9 | Invalid text input | `Arun`, `abc`, `50`, `60` | Exit `1` — `Error: Invalid text input for Subject 1. Please enter a valid number.` | Exit `1` — `Error: Invalid text input for Subject 1. Please enter a valid number.` | **PASS (Identical)** |
| 10 | Missing input (EOF) | `Arun`, `80` (stream ends) | Exit `1` — `Error: Missing input for Subject 2.` | Exit `1` — `Error: Missing input for Subject 2.` | **PASS (Identical)** |
| 11 | Blank mark input | `Arun`, `""`, `50`, `60` | Exit `1` — `Error: Missing input for Subject 1. Please enter a mark between 0 and 100.` | Exit `1` — `Error: Missing input for Subject 1. Please enter a mark between 0 and 100.` | **PASS (Identical)** |
| 12 | Empty student name | `"   "`, `80`, `75`, `90` | Exit `1` — `Error: Student name cannot be empty.` | Exit `1` — `Error: Student name cannot be empty.` | **PASS (Identical)** |
| 13 | Decimal below pass mark | `Deepa`, `34.99`, `90`, `95` | Exit `0` — `Student: Deepa \| Marks: 34.99, 90.00, 95.00 \| Total: 219.99 \| Average: 73.33 \| Result: FAIL` | Exit `0` — `Student: Deepa \| Marks: 34.99, 90.00, 95.00 \| Total: 219.99 \| Average: 73.33 \| Result: FAIL` | **PASS (Identical)** |
| 14 | Mixed alphanumeric text | `Arun`, `80abc`, `50`, `60` | Exit `1` — `Error: Invalid text input for Subject 1. Please enter a valid number.` | Exit `1` — `Error: Invalid text input for Subject 1. Please enter a valid number.` | **PASS (Identical)** |

---

## 3. Summary Counts

- **Number of tests executed:** `14`
- **Passed tests:** `14`
- **Failed tests:** `0`
- **Stderr output across all runs:** Empty (`""`) in both Python and JavaScript.

### Final Test Summary

All **14** automated comparison tests passed (`14 passed, 0 failed`). Both the Python and JavaScript Student Marks Calculators handle normal integers, decimal marks, boundary values (`0`, `35`, `100`, `34.99`), out-of-range numbers (`-1`, `101`), invalid text (`abc`, `80abc`), blank lines, empty names, and premature EOF identically.
