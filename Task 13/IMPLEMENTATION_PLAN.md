# Implementation Plan: Student Search and Filters

**Project:** `E:\ai\Task 13`  
**Application:** Python 3 Student Management CLI  
**Status:** Phases 1–4 are complete; human review remains pending. The search/filter feature already existed, so application functionality was not changed.

## 1. Existing project inspected

The following requested files exist and were reviewed:

- `student_manager.py` — student validation, record creation, persistence, search, filters, and combined query logic.
- `cli.py` — interactive menu, add/display flows, and search/filter prompts.
- `SPECIFICATION.md` — requirements FR-1 through FR-9, including substring search, department and PASS/FAIL filters, combined AND behavior, and tests.
- `DATA_MODEL.md` — record fields: `name`, `register_number`, `department`, `marks`, `total`, `average`, and `status`, plus validation rules.
- `API_DESIGN.md` — public function contracts, including `search_students`, `filter_by_department`, `filter_by_status`, and `query_students`.
- `README.md` — setup, usage, feature claims, test counts, AI workflow notes, and repository link.

The project also already contains `tests/test_student_manager.py`, `tests/test_cli.py`, `DIFF_REVIEW.md`, `HUMAN_REVIEW.md`, `TEST_REPORT.md`, and `requirements.txt`. Prior completion claims were treated as unverified and compared with the actual source, test files, and observed command output. The remaining pytest completion limitation is recorded in `TEST_REPORT.md`.

## 2. Requirements mapped to the existing design

1. Search by partial name or register number using case-insensitive substring matching.
2. Filter by department using a case-insensitive exact match; blank or `ALL` means no department restriction.
3. Filter by `PASS` or `FAIL` using case-insensitive input; invalid nonblank values raise `ValueError`.
4. Allow search, department, and status criteria to be combined with logical AND.
5. Return an empty list for valid queries with no matches and show a friendly empty-results message in the CLI.
6. Preserve the existing add, display, validation, and JSON persistence behavior.

## 3. Current implementation observed

`student_manager.py` already defines the API described in `API_DESIGN.md`. `search_students()` trims and lowercases the query and checks `name` and `register_number`; blank search returns a shallow copy. Department filtering trims and compares case-insensitively, with blank/`ALL` treated as inactive. Status filtering normalizes case, accepts only `PASS`, `FAIL`, blank, or `ALL`, and raises `ValueError` otherwise. `query_students()` composes these filters sequentially. `cli.py` prompts for all three criteria and formats empty results as `No matching student records found.`

Phase 2 inspection and verification confirmed that the described search/filter behavior was already implemented. No functional bug was found, and no application source was changed. Focused tests were added for uncovered cases. The 42-test run printed `PASSED` for every test but did not return a final summary or exit code; a mixed-case register-search test correction made during Phase 3 has not yet been rerun.

## 4. Files considered during planning

| File | Intended handling |
|---|---|
| `student_manager.py` | Verify actual search/filter behavior; modify only to correct a demonstrated requirement or robustness defect. |
| `cli.py` | Verify prompts, invalid-status handling, and no-results output; modify only for a demonstrated CLI gap. |
| `tests/test_student_manager.py` | Inspect existing coverage; add focused cases only where a requirement or edge case is uncovered. |
| `tests/test_cli.py` | Inspect integration coverage; add cases only where CLI behavior is uncovered. |
| `README.md` | Check instructions and claims against verified project files/results; update only inaccurate or missing assignment requirements. |
| `DIFF_REVIEW.md` | Review every changed file and record reasoning, risks, and any corrections. |
| `HUMAN_REVIEW.md` | Retain the human's own review as their work; do not fabricate approval or personal reflection. |
| `TEST_REPORT.md` | Record only test commands actually run and observed output. |

`SPECIFICATION.md`, `DATA_MODEL.md`, and `API_DESIGN.md` are the source documents for expected behavior and should remain unchanged unless an actual inconsistency is identified and explained.

## 5. Work completed and verification record

1. Inspected the existing unit and CLI test files before editing.
2. Ran the original 40-test suite. Each test displayed `PASSED`, but pytest did not return a final summary or exit code.
3. Compared implementation and tests with the specification. The requested feature already existed, so no application code changes were needed.
4. Added search/filter and CLI empty-results test coverage. The suite then displayed 42 individual `PASSED` results, again without a final summary or exit code.
5. Completed the approved Diff Review. It corrected the register-search query to mixed case and strengthened the non-mutation snapshot with `deepcopy`. The mixed-case query correction occurred after the 42 test reports and remains unrerun.
6. Phase 4 documentation records the feature's prior existence, the test-only changes, the available test evidence, and the outstanding verification. `HUMAN_REVIEW.md` remains a template for the student's own review.

## 6. Coverage added and remaining verification

- Partial and full name matches; register-number substring matches.
- Case-insensitive search for both name and register number.
- Blank/whitespace query behavior and no-match results.
- Case-insensitive exact department match, mismatch, and blank/`ALL` behavior.
- `PASS` and `FAIL` filters with lower/mixed-case inputs; invalid status raises `ValueError`.
- Combined name/ID search, department, and status criteria use AND semantics.
- Input records are not mutated by query operations.
- CLI displays the friendly no-results message and handles invalid status without terminating unexpectedly.
- Existing add, display, and persistence flows continue to work.

The additions are in `tests/test_student_manager.py` and `tests/test_cli.py`. The current evidence and limitation are documented in `TEST_REPORT.md`. A complete pytest summary and exit code after the mixed-case query correction are still outstanding.

## 7. Risks and edge cases

- The repository already contains an implementation and documentation claiming completion. Treat those claims as unverified until tests are run.
- Student records are dictionaries. Search/filter helpers assume required keys and string values exist; malformed records could raise `KeyError` or attribute errors. Decide whether such inputs are in scope based on the data-loading contract and tests before changing behavior.
- Blank search intentionally means “no search restriction”; this should be preserved because the CLI explicitly prompts `Enter for all`.
- Department matching is exact after trimming and case folding, while name/ID search is substring matching. Tests and docs should preserve this distinction.
- A valid filter that matches nothing must remain distinct from an invalid filter value.
- The README uses the configured Git remote as its repository URL. Test documentation distinguishes individual pass reports from a completed pytest run.
- Avoid broad refactors or unrelated validation/persistence changes while completing this feature task.

## Current status

The project source remains at `E:\ai\Task 13`; no new application was created. Phases 1–4 are complete. Application functionality remains unchanged; final test completion is not claimed because pytest has not returned its summary or exit code and the last test correction has not been rerun. Human review is pending in `HUMAN_REVIEW.md`.
