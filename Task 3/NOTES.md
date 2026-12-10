# Task 3 – Student Marks Calculator (`NOTES.md`)

## 1. Project Title and Objective

- **Project Title:** Student Marks Calculator (AI-Assisted Development Internship – Task 3)
- **Source File:** `Task 3 └── student_marks.py`
- **Objective:** Build a beginner-friendly Python console application that collects a student's name and marks for three subjects, validates that every mark is a whole number between `0` and `100`, calculates total and average marks, checks whether the student passed or failed (minimum `35` in each subject), and prints a clean result summary.

---

## 2. Programming Language

- **Python** (executed with Python 3)

---

## 3. AI Tool Used

- **GitHub Copilot**

---

## 4. IDE

- **Visual Studio Code**

---

## 5. Actual Prompt Used

From the captured GitHub Copilot Chat screenshot (`screenshots/copilot-student-marks-calculator.jpg`), the visible prompt entered in the **Copilot · Python student marks calculator** panel begins with:

```text
Create a beginner-friendly Python Student Marks Calculator....
```

*(Note: The Copilot Chat UI collapses long prompts with `....` after the first two lines, so only the visible opening text above is quoted verbatim. If you want the full multi-line prompt text recorded, paste the complete prompt from your Copilot Chat history here.)*

---

## 6. AI-Generated Code Suggestions Accepted & Explanations

As shown in `screenshots/copilot-student-marks-calculator.jpg`, GitHub Copilot Chat responded with **`1 file changed +42 -0`** and summarized the five sections created in `Task 3 └── student_marks.py` (matching all 42 lines of the file). Each accepted section is explained below:

### Section A: Reusable Input Validation Function (`lines 5–16`)

*Status: Accepted from GitHub Copilot Chat (`1 file changed +42 -0`, summarized as step 1: `get_mark()`)*

```python
def get_mark(subject_name):
    while True:
        try:
            mark = int(input(f"Enter marks for {subject_name} (0-100): "))
        except ValueError:
            print("Please enter a whole number.")
            continue

        if 0 <= mark <= 100:
            return mark

        print("Marks must be between 0 and 100. Please try again.")
```

**What this code does:**  
Defines a helper function named `get_mark` that takes a subject label (`subject_name`) and keeps asking the user for input inside an infinite `while True` loop until a valid whole number from `0` to `100` is entered, then returns that number.

---

### Section B: Collecting Student Name and Subject Marks (`lines 20–25`)

*Status: Accepted from GitHub Copilot Chat (`+42 -0`, summarized as step 2)*

```python
student_name = input("Enter the student's name: ")

subject_1 = get_mark("Subject 1")
subject_2 = get_mark("Subject 2")
subject_3 = get_mark("Subject 3")
```

**What this code does:**  
Reads the student's name from the keyboard using `input()` and calls `get_mark()` three times—once each for `"Subject 1"`, `"Subject 2"`, and `"Subject 3"`—storing the validated integer marks in `subject_1`, `subject_2`, and `subject_3`.

---

### Section C: Total and Average Calculation (`lines 28–29`)

*Status: Accepted from GitHub Copilot Chat (`+42 -0`, summarized as step 3)*

```python
total_marks = subject_1 + subject_2 + subject_3
average_marks = total_marks / 3
```

**What this code does:**  
Adds all three subject marks together into `total_marks` and divides `total_marks` by `3` to compute `average_marks`.

---

### Section D: Pass / Fail Evaluation (`lines 32–35`)

*Status: Accepted from GitHub Copilot Chat (`+42 -0`, summarized as step 4)*

```python
if subject_1 >= 35 and subject_2 >= 35 and subject_3 >= 35:
    result = "PASS"
else:
    result = "FAIL"
```

**What this code does:**  
Checks whether all three subject scores are at least `35`. Only when every subject meets the minimum threshold (`>= 35`) is `result` set to `"PASS"`; otherwise `result` is set to `"FAIL"`.

---

### Section E: Formatted Result Display (`lines 38–42`)

*Status: Accepted from GitHub Copilot Chat (`+42 -0`, summarized as step 5)*

```python
print("\n--- Student Marks ---")
print(f"Student: {student_name}")
print(f"Total marks: {total_marks}")
print(f"Average marks: {average_marks:.2f}")
print(f"Result: {result}")
```

**What this code does:**  
Prints a clean summary block showing the student's name, total marks, average marks rounded to two decimal places (`:.2f`), and final `"PASS"` or `"FAIL"` status.

---

## 7. Detailed Code Explanation

### A. Input Validation (`get_mark`, lines 5–16)

1. **`while True:`** creates a loop that repeats until `return mark` exits the function with a valid score.
2. **`try ... except ValueError:`** attempts to convert the user's text input into an integer with `int(...)`. If the user types letters (such as `abc`) or decimals (such as `85.5`), Python raises a `ValueError`. The `except` block catches that error, prints `"Please enter a whole number."`, and runs `continue` to restart the loop instead of crashing.
3. **Range check (`if 0 <= mark <= 100:`):** Even if the input is a whole number, negative numbers (like `-5`) or numbers above `100` (like `105`) are invalid marks. If `mark` is within `0` to `100` inclusive, `return mark` sends the valid number back to the caller. Otherwise, it prints `"Marks must be between 0 and 100. Please try again."` and loops again.

### B. Student Details (lines 20–25)

- `student_name = input("Enter the student's name: ")` stores the student's name as text (`str`).
- `subject_1`, `subject_2`, and `subject_3` reuse `get_mark()` rather than repeating validation logic three separate times. This keeps the code cleaner and avoids duplication.

### C. Total and Average Calculation (lines 28–29)

- `total_marks = subject_1 + subject_2 + subject_3` calculates the sum of the three validated integers (maximum possible total is `300`).
- `average_marks = total_marks / 3` uses floating-point division (`/`) so averages like `174 / 3` (`58.0`) or `200 / 3` (`66.666...`) keep decimal precision.

### D. Pass/Fail Condition (lines 32–35)

- The condition `subject_1 >= 35 and subject_2 >= 35 and subject_3 >= 35` uses the logical `and` operator.
- All three comparisons must be `True` for the student to pass. For example, scoring `80`, `34`, and `60` gives an average of `58.00`, but because Subject 2 is `34` (`< 35`), the result is `"FAIL"`.

### E. Result Display (lines 38–42)

- `\n` in `print("\n--- Student Marks ---")` adds a blank line before the summary header for readability.
- Python **f-strings** (`f"..."`) insert variable values directly into the output text.
- `{average_marks:.2f}` formats the floating-point average to exactly **2 decimal places** (for example, `85.00`).

---

## 8. Sample Input and Actual Program Output

The program was executed directly with Python (`python "Task 3 └── student_marks.py"`).

### Sample Run – Test Case 1 (PASS)

**Inputs provided (in order):**
- Student name: `Arun`
- Subject 1: `80`
- Subject 2: `75`
- Subject 3: `90`

**Actual observed output:**

```text
Enter the student's name: Enter marks for Subject 1 (0-100): Enter marks for Subject 2 (0-100): Enter marks for Subject 3 (0-100): 
--- Student Marks ---
Student: Arun
Total marks: 245
Average marks: 81.67
Result: PASS
```

### Sample Run – Test Case 2 (FAIL)

**Inputs provided (in order):**
- Student name: `Ravi`
- Subject 1: `30`
- Subject 2: `40`
- Subject 3: `50`

**Actual observed output:**

```text
Enter the student's name: Enter marks for Subject 1 (0-100): Enter marks for Subject 2 (0-100): Enter marks for Subject 3 (0-100): 
--- Student Marks ---
Student: Ravi
Total marks: 120
Average marks: 40.00
Result: FAIL
```

### Sample Run – Test Case 3 (Invalid Input Recovery)

**Inputs provided (in order):**
- Student name: `Priya`
- Subject 1 attempts: `150` (out of range), `abc` (non-numeric), `-10` (out of range), then `65` (valid)
- Subject 2: `70`
- Subject 3: `75`

**Actual observed output:**

```text
Enter the student's name: Enter marks for Subject 1 (0-100): Marks must be between 0 and 100. Please try again.
Enter marks for Subject 1 (0-100): Please enter a whole number.
Enter marks for Subject 1 (0-100): Marks must be between 0 and 100. Please try again.
Enter marks for Subject 1 (0-100): Enter marks for Subject 2 (0-100): Enter marks for Subject 3 (0-100): 
--- Student Marks ---
Student: Priya
Total marks: 210
Average marks: 70.00
Result: PASS
```

*(Note: When run interactively in the VS Code terminal, each input you type appears immediately after its prompt before moving to the next line; above, inputs were piped via standard input.)*

---

## 9. Testing Details

Three test cases were executed against `Task 3 └── student_marks.py` to verify PASS logic, FAIL logic, and invalid-input recovery:

| Test Case | Scenario Tested | Inputs Provided | Expected Result | Observed Output | Status |
|---|---|---|---|---|---|
| **Test Case 1** | PASS case | Student: `Arun`, Subject 1: `80`, Subject 2: `75`, Subject 3: `90` | Total `245`, Average `81.67`, Result `PASS` | `Total marks: 245`, `Average marks: 81.67`, `Result: PASS` | Passed |
| **Test Case 2** | FAIL case (one subject `< 35` even though average `>= 35`) | Student: `Ravi`, Subject 1: `30`, Subject 2: `40`, Subject 3: `50` | Total `120`, Average `40.00`, Result `FAIL` | `Total marks: 120`, `Average marks: 40.00`, `Result: FAIL` | Passed |
| **Test Case 3** | Invalid input (out-of-range and non-numeric text) | Student: `Priya`, Subject 1 attempts: `150`, `abc`, `-10`, `65`; Subject 2: `70`; Subject 3: `75` | Prompt again with clear error messages for `150`, `abc`, and `-10`, then continue after valid `65`, `70`, `75` | Printed `"Marks must be between 0 and 100. Please try again."` for `150` and `-10`, `"Please enter a whole number."` for `abc`, re-prompted each time, and completed with `Total marks: 210`, `Average marks: 70.00`, `Result: PASS` | Passed |

### Observed Program Notes

- No bugs were found in `Task 3 └── student_marks.py` across the executed test cases.
- Because `get_mark()` uses `int(...)`, decimal marks (such as `75.5`) are treated as non-whole numbers and prompt `"Please enter a whole number."`.
- `student_name` uses `input()` directly without an empty-string check, so pressing `Enter` without typing a name is accepted as an empty name.

---

## Screenshot Evidence

![VS Code showing Task 3 student_marks.py, GitHub Copilot Chat generation, and terminal output](screenshots/copilot-student-marks-calculator.jpg)

**What this screenshot demonstrates:**
- **Copilot Chat (Right panel):** Shows the prompt *"Create a beginner-friendly Python Student Marks Calculator...."* along with Copilot's 5-step summary and `1 file changed +42 -0` creation of `student_marks.py`.
- **Editor & Explorer (Left & Center panels):** Shows `Task 3` in the `ai` workspace with `Task 3 └── student_marks.py` open (lines 27–42 visible).
- **Terminal Execution (Bottom panel):** Shows the program executed with Python 3.13 (`python.exe 'e:\ai\Task 3\Task 3 └── student_marks.py'`) for student `gow`, producing `Total marks: 140`, `Average marks: 46.67`, and `Result: FAIL`.

---

## 10. Learning Outcomes and Conclusion

### Learning Outcomes

- Learned how to structure a small Python program using a reusable function (`get_mark`) to avoid repeating input validation code.
- Practiced defensive input handling using `while True`, `try / except ValueError`, and range comparisons (`0 <= mark <= 100`).
- Applied arithmetic operators (`+`, `/`), logical `and` conditions for multi-subject pass criteria (`>= 35`), and f-string formatting (`:.2f`).
- Verified program behavior across normal, boundary, failure, and invalid-input test cases rather than assuming generated code works without testing.

### Conclusion

In Task 3, the Student Marks Calculator (`Task 3 └── student_marks.py`) successfully collects student details, enforces valid whole-number marks between `0` and `100`, computes total and average scores accurately, applies a strict per-subject pass threshold of `35`, and presents clear terminal output. Running structured test cases confirmed both the calculations and error recovery work reliably.
