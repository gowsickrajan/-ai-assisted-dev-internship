# Student Manager

A small Python command-line application for creating, viewing, searching, and filtering student academic records. Student records are validated and stored in a local JSON file.

## Project overview

The application separates record validation, search, filtering, and JSON persistence in `student_manager.py` from terminal menus and display in `cli.py`. It records each student's name, register number, department, marks, total, average, and PASS/FAIL status.

**The Search and Filter feature already existed in the project before this Task 13 work.** This work reviewed the existing feature and added test coverage for edge cases; it did not add or rewrite application functionality.

## Search and filters

From the application menu, choose **3. Search and filter students**. Enter any combination of:

- A partial or full name, or part of a register number. Matching is case-insensitive.
- A department code or name. Department matching is case-insensitive and exact.
- `PASS` or `FAIL` status. Status input is case-insensitive.

Search checks the name or register number. Department and status criteria combine with search using AND logic. Press Enter or type `ALL` for a filter you do not want to apply. A query with no matches displays a friendly empty-results message. Invalid status values are reported to the user.

The application also supports adding students, displaying all records, calculating totals/averages/status, and saving/loading JSON data. Adding a student writes to `students.json` in the project directory by default.

## Requirements

- Python 3.10 or later.
- Application code uses only the Python standard library.
- `pytest` is required for the automated tests and is listed in `requirements.txt`.

## Install

The configured Git remote for this project is [gowsickrajan/-ai-assisted-dev-internship](https://github.com/gowsickrajan/-ai-assisted-dev-internship); Task 13 is in its `Task 13` directory.

### Windows PowerShell

```powershell
git clone https://github.com/gowsickrajan/-ai-assisted-dev-internship.git internship-repo
Set-Location -LiteralPath '.\internship-repo\Task 13'
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

### macOS or Linux

```bash
git clone https://github.com/gowsickrajan/-ai-assisted-dev-internship.git internship-repo
cd "internship-repo/Task 13"
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
```

If the project is already available locally, open a terminal in its `Task 13` directory and start with the virtual-environment commands.

## Run the application

From the `Task 13` directory:

```powershell
python cli.py
```

Use menu options 1 through 4 to add a student, display all students, search/filter records, or exit.

## Run tests

From the `Task 13` directory:

```powershell
python -m pytest -v
```

The suite currently contains 42 tests: 35 student-manager tests and 7 CLI tests. In the latest recorded run, all 42 test cases individually displayed `PASSED`, but pytest did not return its final summary or process exit code. A test assertion was adjusted after that run and has not been rerun. See [TEST_REPORT.md](TEST_REPORT.md) for the complete evidence and outstanding verification; the current source should not be described as fully verified yet.

## Additional tests from this task

The existing feature was already implemented. This task added tests for full-name search, blank department and status filters, `ALL` status handling, Unicode JSON round-trip, and the CLI no-results message. It also strengthened the non-mutation test to compare against a deep copy. During diff review, the register-number search query was changed to mixed case so it actually checks case-insensitive matching. That correction has not been rerun.

## AI coding workflow and lessons learned

**AI coding agent used:** OpenAI Codex.

I learned to locate and read the actual project before making changes. The feature was already present, so the useful work was to compare its tests with the requirements and add only missing coverage. Reviewing the diff also caught a test query whose uppercase spelling failed to prove case-insensitive register-number search. Finally, individual `PASSED` lines are not the same as a completed test run with a summary and exit code; the report records that distinction rather than claiming full verification.

## Project documents

- [SPECIFICATION.md](SPECIFICATION.md) — behavior and acceptance criteria.
- [DATA_MODEL.md](DATA_MODEL.md) — student record fields and validation.
- [API_DESIGN.md](API_DESIGN.md) — module function contracts.
- [IMPLEMENTATION_PLAN.md](IMPLEMENTATION_PLAN.md) — plan and actual workflow status.
- [DIFF_REVIEW.md](DIFF_REVIEW.md) — AI-generated diff findings; human approval is pending.
- [HUMAN_REVIEW.md](HUMAN_REVIEW.md) — blank template for the student's own review.
- [TEST_REPORT.md](TEST_REPORT.md) — actual test commands, observed output, and limitations.
