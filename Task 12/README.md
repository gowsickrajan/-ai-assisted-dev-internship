# Task 12 – Git Workflow with AI

**Internship:** Training Trains – AI-Assisted Development Internship  
**Task:** Task 12 – Git Workflow with AI  
**Repository:** https://github.com/gowsickrajan/-ai-assisted-dev-internship  
**Feature Branch:** `feature/student-grade-calculator`

---

## 1. Task Objective

Build a simple Python Student Grade Calculator on a dedicated Git feature branch (`feature/student-grade-calculator`), prepare small meaningful commits, draft and critically edit AI-generated commit messages and a pull request description, and explain why the human developer remains responsible for every line merged into `main`.

---

## 2. Feature Branch Workflow Followed

1. Verified `main` was clean of Task 12 files and switched to a dedicated branch:
   ```powershell
   git checkout -b feature/student-grade-calculator
   ```
2. Kept `main` untouched (no Task 12 changes committed directly on `main`).
3. Made small, focused commits inside `Task 12/` only (without staging unrelated files or pushing/merging without permission).
4. Reviewed and corrected AI-suggested commit messages ([`COMMITS.md`](COMMITS.md)) and pull request text ([`PULL_REQUEST.md`](PULL_REQUEST.md)).

---

## 3. Commits on `feature/student-grade-calculator`

1. `18c67af` — `Add Student Grade Calculator with mark validation and pass/fail logic` (`Task 12/grade_calculator.py`)
2. `4f691df` — `Add pytest unit and CLI tests for Student Grade Calculator` (`Task 12/tests/test_grade_calculator.py`)
3. *(Documentation commit)* — `Add Task 12 commit log, pull request draft, and review documentation` (`Task 12/*.md`)

---

## 4. How to Run and Test the Project

### Run the Calculator

```powershell
python "Task 12/grade_calculator.py"
```

### Run the Tests

```powershell
python -m pytest "Task 12/tests/test_grade_calculator.py" -v
```

**Observed Test Results:**
- CLI sample runs: `Ananya` (`80, 75, 90` -> `Total: 245/300`, `Average: 81.67`, `Result: PASS`) and `Ravi` (`85, 34, 90` -> `Total: 209/300`, `Average: 69.67`, `Result: FAIL`).
- `pytest`: **`9 passed in 0.13s`** (all 9 unit and mocked-input CLI tests passed).

---

## Execution and Git Workflow Evidence

### 1. Student Grade Calculator PASS Output and `pytest` Execution

![Student Grade Calculator PASS output and pytest 9 passed](screenshots/pass-and-pytest-output.png)

This VS Code terminal screenshot shows two verified runs inside `E:\ai\Task 12` (on the checked-out `feature/student-grade-calculator` branch shown in the bottom-left status bar):
- **`python grade_calculator.py` (PASS run):** Entered student `gow` with marks `40`, `50`, and `60`, producing `Total: 150/300`, `Average: 50.00`, and `Result: PASS`.
- **`python -m pytest tests/test_grade_calculator.py -v`:** Collected `9 items` and all 9 tests passed (`9 passed in 0.09s`).

### 2. Student Grade Calculator FAIL Output

> [!NOTE]
> **Pending Screenshot:** Upload a terminal screenshot running `python grade_calculator.py` with at least one mark below `35` showing `Result: FAIL`, and save it inside `screenshots/` (for example, `screenshots/fail-output.png`).

### 3. Git Feature Branch and Commit History

> [!NOTE]
> **Pending Screenshot:** Upload a terminal screenshot showing `git branch` and `git log -n 4 --oneline` on `feature/student-grade-calculator`, and save it inside `screenshots/` (for example, `screenshots/git-branch-history.png`).

---

## 5. Git Commands to Push & Open a Pull Request (Manual Next Steps)

Because pushing and merging require your explicit permission, `feature/student-grade-calculator` has **not** been pushed or merged yet. When ready:

```powershell
# 1. Inspect branch and commit history
git status
git log -n 4 --oneline

# 2. Push the feature branch to GitHub (do NOT push directly to main)
git push -u origin feature/student-grade-calculator
```

Then open GitHub (`https://github.com/gowsickrajan/-ai-assisted-dev-internship`), click **Compare & pull request** for `feature/student-grade-calculator` -> `main`, and paste the final PR title and description from [`PULL_REQUEST.md`](PULL_REQUEST.md).

---

## 6. Documentation & Project Files

```text
Task 12/
├── README.md                        # Task 12 overview, workflow, and test instructions (this file)
├── grade_calculator.py              # Student Grade Calculator (0-100 validation, >= 35 PASS rule)
├── tests/
│   └── test_grade_calculator.py     # 9 pytest unit and CLI tests
├── COMMITS.md                       # AI vs. human-reviewed commit messages
├── PULL_REQUEST.md                  # AI draft vs. final human-edited PR title & description
├── AI_REVIEW.md                     # How AI helped and where it needed correction
├── HUMAN_REVIEW.md                  # Why developers own every merged line
└── screenshots/
    └── pass-and-pytest-output.png   # Captured PASS run and pytest (9 passed) screenshot
```

- Commit log & rationale: [`COMMITS.md`](COMMITS.md)
- Pull request draft & edits: [`PULL_REQUEST.md`](PULL_REQUEST.md)
- AI assistance review: [`AI_REVIEW.md`](AI_REVIEW.md)
- Human responsibility notes: [`HUMAN_REVIEW.md`](HUMAN_REVIEW.md)
- Python program: [`grade_calculator.py`](grade_calculator.py)
- Automated tests: [`tests/test_grade_calculator.py`](tests/test_grade_calculator.py)
