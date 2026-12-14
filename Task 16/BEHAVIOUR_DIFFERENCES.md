# Behaviour Differences (`BEHAVIOUR_DIFFERENCES.md`)

**Python Tested:** `python/student_marks.py` (`Python 3.13.1`)  
**JavaScript Tested:** `javascript/student_marks.js` (`Node.js v24.11.1`)  
**Comparison Script:** [`tests/compare_results.py`](tests/compare_results.py)

---

## 1. Observed Test Comparison Table

Every test case below was executed with identical `stdin` input using `compare_results.py`.

| Test case | Python result | JavaScript result | Same or different | Explanation |
|---|---|---|---|---|
| 1. Passing marks (`Arun`, `80, 75, 90`) | Exit `0`; Total `245.00`, Avg `81.67`, `Result: PASS` | Exit `0`; Total `245.00`, Avg `81.67`, `Result: PASS` | **Same** | Both validate inputs as finite floats/numbers, compute exact totals and averages, and format to 2 decimal places (`f"{:.2f}"` vs `.toFixed(2)`). |
| 2. Failing marks (`Ravi`, `30, 70, 80`) | Exit `0`; Total `180.00`, Avg `60.00`, `Result: FAIL` | Exit `0`; Total `180.00`, Avg `60.00`, `Result: FAIL` | **Same** | Both check every subject `>= 35` (`all(...)` vs `.every(...)`), so `30` triggers `FAIL` despite an average of `60.00`. |
| 3. Minimum passing marks (`Meena`, `35, 35, 35`) | Exit `0`; Total `105.00`, Avg `35.00`, `Result: PASS` | Exit `0`; Total `105.00`, Avg `35.00`, `Result: PASS` | **Same** | Both use inclusive `>= 35` comparison on all three subjects. |
| 4. Zero marks (`Karthik`, `0, 0, 0`) | Exit `0`; Total `0.00`, Avg `0.00`, `Result: FAIL` | Exit `0`; Total `0.00`, Avg `0.00`, `Result: FAIL` | **Same** | Both accept `0` as a valid lower-boundary mark (`0 <= mark <= 100`) and evaluate `0 >= 35` as `FAIL`. |
| 5. Maximum marks (`Divya`, `100, 100, 100`) | Exit `0`; Total `300.00`, Avg `100.00`, `Result: PASS` | Exit `0`; Total `300.00`, Avg `100.00`, `Result: PASS` | **Same** | Both accept `100` as a valid upper-boundary mark (`0 <= mark <= 100`). |
| 6. Negative mark (`Arun`, `-1, 50, 60`) | Exit `1`; `Error: Marks for Subject 1 must be between 0 and 100.` | Exit `1`; `Error: Marks for Subject 1 must be between 0 and 100.` | **Same** | Both reject `-1` immediately before reading remaining marks. |
| 7. Above maximum (`Arun`, `101, 50, 60`) | Exit `1`; `Error: Marks for Subject 1 must be between 0 and 100.` | Exit `1`; `Error: Marks for Subject 1 must be between 0 and 100.` | **Same** | Both reject `101` immediately with the same range error message. |
| 8. Decimal marks (`Ananya`, `75.5, 80.5, 90.5`) | Exit `0`; Total `246.50`, Avg `82.17`, `Result: PASS` | Exit `0`; Total `246.50`, Avg `82.17`, `Result: PASS` | **Same** | Both support floating-point decimal marks and produce identical 2-decimal formatted outputs. |
| 9. Invalid text input (`Arun`, `'abc'`) | Exit `1`; `Error: Invalid text input for Subject 1. Please enter a valid number.` | Exit `1`; `Error: Invalid text input for Subject 1. Please enter a valid number.` | **Same** | Python `float("abc")` raises `ValueError`; JS regex `/^[+-]?(\d+(\.\d*)?\|\.\d+)$/` rejects `"abc"`. |
| 10. Missing input (`Arun`, `80`, EOF) | Exit `1`; `Error: Missing input for Subject 2.` | Exit `1`; `Error: Missing input for Subject 2.` | **Same** | Python catches `EOFError` in `input()`; Node.js resolves buffered `readline` `'close'` event as EOF. |
| 11. Blank mark input (`Arun`, `""`) | Exit `1`; `Error: Missing input for Subject 1. Please enter a mark between 0 and 100.` | Exit `1`; `Error: Missing input for Subject 1. Please enter a mark between 0 and 100.` | **Same** | Both trim whitespace and check for empty string before numeric conversion (preventing JS `Number("") === 0`). |
| 12. Empty student name (`"   "`) | Exit `1`; `Error: Student name cannot be empty.` | Exit `1`; `Error: Student name cannot be empty.` | **Same** | Both `.strip()` / `.trim()` the name and reject blank strings. |
| 13. Decimal below pass boundary (`Deepa`, `34.99, 90, 95`) | Exit `0`; Total `219.99`, Avg `73.33`, `Result: FAIL` | Exit `0`; Total `219.99`, Avg `73.33`, `Result: FAIL` | **Same** | Both keep exact decimal comparison `34.99 >= 35` (`False` / `false`) without premature rounding. |
| 14. Mixed alphanumeric text (`Arun`, `'80abc'`) | Exit `1`; `Error: Invalid text input for Subject 1. Please enter a valid number.` | Exit `1`; `Error: Invalid text input for Subject 1. Please enter a valid number.` | **Same** | JS avoids `parseFloat("80abc")` (which would silently parse `80`) by validating the whole string with regex first. |

---

## 2. Summary of Findings

- **Unintended differences in final verified programs:** **None.** Across all 14 automated test cases, both `python/student_marks.py` and `javascript/student_marks.js` produced identical normalized output and exit codes.
- **Intentional & preventive alignment adjustments made during conversion:**
  1. **Empty string conversion in JavaScript (`Number("") === 0`):** Without an explicit `cleaned === ""` check, JavaScript's `Number("")` evaluates to `0`, which would accept blank input as zero marks instead of rejecting it. Both programs explicitly check for empty strings first.
  2. **Partial parsing in JavaScript (`parseFloat("80abc") === 80`):** JavaScript's `parseFloat` stops at invalid characters instead of failing like Python's `float()`. Using a full-string decimal regex in `student_marks.js` aligns it with Python's strict parsing.
  3. **Underscore literals in Python (`float("5_0") === 50.0`):** Python accepts numeric underscores inside `float()`, whereas JavaScript's `Number("5_0")` returns `NaN`. `student_marks.py` explicitly rejects `"_"` so both reject non-standard number text uniformly.
  4. **Default float vs Number string formatting (`245.0` vs `245`):** Unformatted string conversion prints `245.0` in Python vs `245` in JavaScript. Both programs format numeric output to 2 decimal places (`f"{value:.2f}"` in Python, `value.toFixed(2)` in JavaScript) for consistent display.
  5. **Line endings on Windows (`\r\n` vs `\n`):** On Windows, Python stdout defaults to CRLF (`\r\n`), whereas Node.js `console.log` writes LF (`\n`). `tests/compare_results.py` normalizes `\r\n` to `\n` before comparing outputs.
