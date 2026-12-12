# Test Report

**Project:** `E:\ai\Task 13`  
**Environment observed:** Windows, Python 3.13.1, pytest 9.2.0, pluggy 1.7.0, anyio 4.13.0  
**Current test files:** `tests/test_student_manager.py` and `tests/test_cli.py`

## Current evidence

The latest full-suite command was run after Phase 2 was accepted:

```powershell
python -m pytest -v
```

Pytest collected 42 items. It printed an individual `PASSED` result for each of the 42 tests, including the final line:

```text
tests/test_student_manager.py::test_unicode_student_data_round_trips_through_json PASSED [100%]
```

The command did not return a final pytest summary or process exit code. I waited more than 150 seconds after the test output and the command session remained open. The accurate evidence is **42 individual PASSED reports observed**. The final passed, failed, and skipped counts and exit code are **unavailable**. No test failures, skips, errors, or warnings appeared in the captured test output, but the missing final summary means those totals cannot be confirmed.

### Individual outcomes reported

The 42 test cases that displayed `PASSED` were:

```text
tests/test_cli.py::test_format_students_table_empty_and_populated
tests/test_cli.py::test_cli_add_display_and_persist_student
tests/test_cli.py::test_cli_duplicate_register_number_shows_error
tests/test_cli.py::test_cli_mark_validation_recovers_from_bad_inputs
tests/test_cli.py::test_cli_search_and_combined_filters
tests/test_cli.py::test_cli_search_with_no_matches_shows_friendly_message
tests/test_cli.py::test_cli_invalid_menu_choice_recovers
tests/test_student_manager.py::test_add_valid_student_normalizes_and_computes_fields
tests/test_student_manager.py::test_duplicate_register_number_rejected_case_insensitively
tests/test_student_manager.py::test_invalid_name_rejected[]
tests/test_student_manager.py::test_invalid_name_rejected[   ]
tests/test_student_manager.py::test_invalid_name_rejected[A]
tests/test_student_manager.py::test_invalid_name_rejected[AAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAA]
tests/test_student_manager.py::test_invalid_name_rejected[123]
tests/test_student_manager.py::test_invalid_register_number_rejected[]
tests/test_student_manager.py::test_invalid_register_number_rejected[  ]
tests/test_student_manager.py::test_invalid_register_number_rejected[AB]
tests/test_student_manager.py::test_invalid_register_number_rejected[CS 2026]
tests/test_student_manager.py::test_invalid_register_number_rejected[CS@2026]
tests/test_student_manager.py::test_invalid_register_number_rejected[RRRRRRRRRRRRRRRRRRRRR]
tests/test_student_manager.py::test_invalid_department_rejected[]
tests/test_student_manager.py::test_invalid_department_rejected[ ]
tests/test_student_manager.py::test_invalid_department_rejected[X]
tests/test_student_manager.py::test_invalid_department_rejected[DDDDDDDDDDDDDDDDDDDDDDDDDDDDDDD]
tests/test_student_manager.py::test_invalid_marks_rejected[bad_marks0]
tests/test_student_manager.py::test_invalid_marks_rejected[bad_marks1]
tests/test_student_manager.py::test_invalid_marks_rejected[bad_marks2]
tests/test_student_manager.py::test_invalid_marks_rejected[bad_marks3]
tests/test_student_manager.py::test_invalid_marks_rejected[bad_marks4]
tests/test_student_manager.py::test_invalid_marks_rejected[bad_marks5]
tests/test_student_manager.py::test_pass_fail_boundaries
tests/test_student_manager.py::test_empty_marks_calculations_raise
tests/test_student_manager.py::test_load_missing_file_returns_empty_list
tests/test_student_manager.py::test_save_and_load_round_trip
tests/test_student_manager.py::test_load_invalid_json_raises_value_error
tests/test_student_manager.py::test_load_non_dict_elements_raises_value_error
tests/test_student_manager.py::test_non_string_query_inputs_raise_value_error
tests/test_student_manager.py::test_search_by_name_and_register_number
tests/test_student_manager.py::test_filter_by_department_case_insensitive
tests/test_student_manager.py::test_filter_by_status_and_invalid_status
tests/test_student_manager.py::test_combined_query_students_uses_and_logic_and_does_not_mutate
tests/test_student_manager.py::test_unicode_student_data_round_trips_through_json
```

The output corresponds to 35 collected student-manager cases (including parametrized cases) and 7 CLI cases.

## Run history

| Run | Command | Collected | Observed result | Completion status |
|---|---|---:|---|---|
| Existing-suite baseline before adding tests | `python -m pytest -v` | 40 | All 40 test cases individually displayed `PASSED`. | No final summary or exit code was returned. |
| Full suite after Phase 2 test additions | `python -m pytest -v` | 42 | All 42 test cases individually displayed `PASSED`. | No final summary or exit code was returned. |
| Requested rerun after Phase 2 acceptance | `python -m pytest -v` | 42 | All 42 test cases individually displayed `PASSED`. | Still open after more than 150 seconds; no final summary or exit code. |

## Runner investigation

Several diagnostic invocations also printed the completed test progress but did not produce a normal summary. These do not replace a clean run of the standard command:

- `python -m pytest -q` printed 40 progress dots and `[100%]`, but no final summary or exit status was captured.
- `python -m pytest -q` with `PYTEST_DISABLE_PLUGIN_AUTOLOAD=1` printed 40 progress dots and `[100%]`, but did not return a summary.
- A no-terminal invocation with `-q` was rejected as an unrecognized option (exit code 4); it collected no tests and is not a test result.
- A temporary custom reporter invocation printed 42 individual `PASSED` outcomes but did not finish normally. The temporary reporter file was removed and is not part of the project.

The cause of the open command session has not been established. Process inspection from a separate shell could not access CIM process details, so no root cause is claimed.

## Post-run correction not yet tested

During Diff Review, the register-number query in `test_search_by_name_and_register_number` was corrected from an uppercase query to mixed case (`"eC2026"`) so it actually tests case-insensitive matching against the uppercase stored ID. This edit happened after the latest 42 individual `PASSED` reports and has **not been rerun**.

## Outstanding verification

Run `python -m pytest -v` again after the mixed-case query correction and capture a natural process exit, final pytest summary, passed/failed/skipped totals, exit code, and any warnings or errors. Until then, the current test suite is not fully verified.
