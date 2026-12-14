# Language Conversion Notes (`CONVERSION_NOTES.md`)

This document explains how [`python/student_marks.py`](python/student_marks.py) was converted to [`javascript/student_marks.js`](javascript/student_marks.js) using idiomatic Node.js JavaScript while keeping user-facing behavior consistent.

---

## 1. Python and JavaScript Syntax Differences

| Concept | Python (`student_marks.py`) | JavaScript (`student_marks.js`) |
|---|---|---|
| Block structure | Indentation and colons (`:`) | Curly braces `{ ... }` and semicolons (`;`) |
| Constants & variables | Uppercase naming convention (`PASS_MARK = 35.0`), dynamic assignment | `const` for constants/bindings and `let` for reassignable loop counters |
| Function definition | `def validate_mark(raw_mark, subject_number):` | `function validateMark(rawMark, subjectNumber) { ... }` |
| Naming style | `snake_case` (`validate_name`, `calculate_summary`) | `camelCase` (`validateName`, `calculateSummary`) |
| String formatting | f-strings: `f"Total: {total:.2f}"` | Template literals: `` `Total: ${total.toFixed(2)}` `` |
| Entry point check | `if __name__ == "__main__":` | `if (require.main === module) { main(); }` |

---

## 2. Input Handling (Synchronous vs Asynchronous)

- **Python (`input()`):** Built-in `input(prompt)` is synchronous—it pauses the program, prints the prompt, reads one line from standard input (`stdin`), and raises `EOFError` if the input stream ends early.
- **JavaScript (`node:readline`):** Node.js standard input is asynchronous and event-driven. Instead of calling a synchronous `fs.readFileSync(0)` trick (which breaks interactive typing), `student_marks.js` uses `readline.createInterface({ input: process.stdin })` wrapped in a `createLineReader()` helper with a small line queue and `'close'` event tracking. This makes both interactive terminal typing and automated multiline piped input (`stdin`) work reliably without dropping lines on fast streams.

---

## 3. Data Types & Type Conversion

- **Numbers:** Python separates `int` and `float`, whereas JavaScript has a single IEEE-754 `Number` type for both integers and decimals.
- **Return structures:** `calculate_summary()` in Python returns a tuple `(total, average, status)`; in JavaScript, `calculateSummary()` returns an object `{ total, average, status }`.
- **String-to-number pitfalls resolved during conversion:**
  - In Python, `float("")` and `float("80abc")` both raise `ValueError`.
  - In JavaScript, `Number("")` returns `0`, `Number("0x50")` returns `80`, and `parseFloat("80abc")` returns `80`!
  - To prevent silent bugs, `validateMark()` trims the input, rejects empty strings (`cleaned === ""`), checks the full string against `/^[+-]?(\d+(\.\d*)?|\.\d+)$/`, converts with `Number(cleaned)`, and verifies `Number.isFinite(mark)`.
  - Similarly, `validate_mark()` in Python rejects `"_"` (because Python `float("5_0")` evaluates to `50.0` while JS rejects it) and checks `math.isfinite(mark)`.

---

## 4. Number Calculations & Formatting

- **Total:** Python uses `sum(marks)`; JavaScript uses `marks.reduce((sum, mark) => sum + mark, 0)`.
- **Pass condition:** Python uses `all(mark >= PASS_MARK for mark in marks)`; JavaScript uses `marks.every((mark) => mark >= PASS_MARK)`.
- **Decimal display:** Unformatted `str(245.0)` in Python outputs `"245.0"`, while `String(245.0)` in JavaScript outputs `"245"`. Formatting both with 2 decimal places (`f"{total:.2f}"` and `total.toFixed(2)`) produces `"245.00"` in both languages and displays decimal marks like `75.50` clearly.

---

## 5. Validation & Error Handling

- Both versions validate:
  - Non-empty student name (`validate_name` / `validateName`).
  - Non-empty mark line, valid finite decimal syntax, and inclusive bounds `0 <= mark <= 100` (`validate_mark` / `validateMark`).
  - Missing lines / premature EOF (`EOFError` in Python; buffered `'close'` rejection in Node.js).
- **Exceptions & exit codes:**
  - Python raises `ValueError("Error: ...")` and catches it in `main()`, printing the message and returning `1` via `sys.exit(main())`.
  - JavaScript throws `new Error("Error: ...")` and catches it in `async function main()`, printing `error.message` and setting `process.exitCode = 1` while closing the `readline` interface in a `finally` block so Node exits cleanly.

---

## 6. Changes Made During Conversion

1. Replaced Python's synchronous `input()` + `EOFError` flow with a `Promise`-based buffered `readline` reader (`createLineReader()`) in Node.js.
2. Replaced `parseFloat()` with strict regex + `Number()` + `Number.isFinite()` validation so strings like `"80abc"` and `""` do not slip through.
3. Added `"_"` rejection in Python and aligned `.2f` / `.toFixed(2)` formatting so both CLI reports match character-for-character.
4. Verified Node.js on Windows outputs `\n` while Python outputs `\r\n`, and normalized line endings in `tests/compare_results.py`.

---

## 7. What I Learned

- Translating code between languages is never a line-by-line syntax swap; built-in type coercion rules (like JavaScript's `Number("") === 0` or `parseFloat("80abc") === 80`) can create silent bugs if you do not test edge cases.
- Asynchronous `stdin` in Node.js behaves very differently from blocking `input()` in Python when test runners send multiple lines at once—buffering `'line'` events avoids race conditions.
- Running an automated comparison script with identical test inputs immediately exposes subtle formatting or validation discrepancies between two implementations.
