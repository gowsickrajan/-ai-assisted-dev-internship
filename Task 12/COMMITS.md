# Commit Messages Comparison (`COMMITS.md`)

**Branch:** `feature/student-grade-calculator`  
**Repository:** https://github.com/gowsickrajan/-ai-assisted-dev-internship

This log records each small commit on `feature/student-grade-calculator`, comparing the initial AI-suggested commit message against the final human-reviewed commit message.

---

## Commit 1 (`18c67af`) – Student Grade Calculator Implementation

- **Files Changed:** `Task 12/grade_calculator.py` (`+63` lines)
- **Original AI Suggestion:**
  ```text
  Update grade_calculator.py with student marks code
  ```
- **Why the AI Suggestion Needed Editing:**
  - It says *"Update"*, even though this is a brand-new file (`create mode 100644`).
  - It is too vague—it does not mention validation (`0–100`) or the pass/fail rule (`>= 35`).
- **Final Corrected Commit Message:**
  ```text
  Add Student Grade Calculator with mark validation and pass/fail logic
  ```
- **Why the Final Message Is Accurate:**
  Uses imperative `"Add"` for a new file and accurately states the exact scope implemented in `grade_calculator.py`: student name/three-mark input, `0–100` integer validation, total/average calculation, and per-subject `>= 35` pass/fail evaluation.

---

## Commit 2 (`4f691df`) – Automated Test Suite

- **Files Changed:** `Task 12/tests/test_grade_calculator.py` (`+95` lines)
- **Original AI Suggestion:**
  ```text
  Add complete unit tests with 100% coverage for grade calculator
  ```
- **Why the AI Suggestion Needed Editing:**
  - Claims *"100% coverage"* even though no coverage tool (`pytest-cov` / `coverage.py`) was run.
  - Does not mention that the suite tests both unit functions and CLI `main()` output via `pytest`.
- **Final Corrected Commit Message:**
  ```text
  Add pytest unit and CLI tests for Student Grade Calculator
  ```
- **Why the Final Message Is Accurate:**
  States the framework (`pytest`) and exact test types included (unit tests for helper functions and end-to-end CLI tests for `main()`) without making unverified coverage claims.

---

## Commit 3 (Documentation Commit) – Git Workflow & Review Docs

- **Files Changed:** `Task 12/COMMITS.md`, `Task 12/PULL_REQUEST.md`, `Task 12/AI_REVIEW.md`, `Task 12/HUMAN_REVIEW.md`, `Task 12/README.md`
- **Original AI Suggestion:**
  ```text
  Update docs and readme
  ```
- **Why the AI Suggestion Needed Editing:**
  - Generic *"Update docs"* hides which documentation artifacts were added and which task they belong to.
- **Final Corrected Commit Message:**
  ```text
  Add Task 12 commit log, pull request draft, and review documentation
  ```
- **Why the Final Message Is Accurate:**
  Clearly identifies Task 12 and lists the exact documentation deliverables added in this commit (commit history review, PR description draft, AI/human review notes, and README).
