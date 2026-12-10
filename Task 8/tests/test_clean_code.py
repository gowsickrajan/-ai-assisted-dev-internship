"""Baseline and regression tests for Task 8 (comparing clean_code against messy_code)."""

import importlib.util
from pathlib import Path

TASK8_DIR = Path(__file__).resolve().parent.parent
MESSY_PATH = TASK8_DIR / "original_code" / "messy_code.py"
CLEAN_PATH = TASK8_DIR / "refactored_code" / "clean_code.py"


def load_module(path: Path, name: str):
    spec = importlib.util.spec_from_file_location(name, path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def run_program(module, monkeypatch, capsys, inputs):
    values = iter(inputs)
    monkeypatch.setattr("builtins.input", lambda _prompt="": next(values))
    module.main()
    return capsys.readouterr().out


def test_single_student_pass_and_scholarship_eligible(monkeypatch, capsys):
    clean = load_module(CLEAN_PATH, "clean_code")
    out = run_program(clean, monkeypatch, capsys, ["1", "Ananya", "90", "92", "88", "95"])

    assert "Total: 270/300" in out
    assert "Average: 90.00" in out
    assert "Grade: A" in out
    assert "Status: PASS" in out
    assert "Scholarship: ELIGIBLE" in out
    assert "Passed: 1" in out
    assert "Scholarship Eligible: 1" in out


def test_student_fails_when_attendance_below_75(monkeypatch, capsys):
    clean = load_module(CLEAN_PATH, "clean_code")
    out = run_program(clean, monkeypatch, capsys, ["1", "Kiran", "95", "95", "95", "74"])

    assert "Average: 95.00" in out
    assert "Grade: A" in out
    assert "Attendance: 74%" in out
    assert "Status: FAIL" in out
    assert "Scholarship: NOT ELIGIBLE" in out


def test_student_fails_when_one_subject_below_35(monkeypatch, capsys):
    clean = load_module(CLEAN_PATH, "clean_code")
    out = run_program(clean, monkeypatch, capsys, ["1", "Ravi", "80", "30", "70", "85"])

    assert "Total: 180/300" in out
    assert "Average: 60.00" in out
    assert "Grade: C" in out
    assert "Status: FAIL" in out
    assert "Scholarship: NOT ELIGIBLE" in out


def test_minimum_passing_boundaries_35_marks_75_attendance(monkeypatch, capsys):
    clean = load_module(CLEAN_PATH, "clean_code")
    out = run_program(clean, monkeypatch, capsys, ["1", "Karthik", "35", "35", "35", "75"])

    assert "Total: 105/300" in out
    assert "Average: 35.00" in out
    assert "Grade: D" in out
    assert "Status: PASS" in out
    assert "Scholarship: NOT ELIGIBLE" in out


def test_marks_zero_and_100_boundaries_accepted(monkeypatch, capsys):
    clean = load_module(CLEAN_PATH, "clean_code")
    out = run_program(clean, monkeypatch, capsys, ["1", "Meena", "0", "100", "50", "80"])

    assert "Total: 150/300" in out
    assert "Average: 50.00" in out
    assert "Grade: D" in out
    assert "Status: FAIL" in out


def test_scholarship_exact_threshold_85_average_90_attendance(monkeypatch, capsys):
    clean = load_module(CLEAN_PATH, "clean_code")
    out = run_program(clean, monkeypatch, capsys, ["1", "Deepa", "85", "85", "85", "90"])

    assert "Average: 85.00" in out
    assert "Grade: B" in out
    assert "Status: PASS" in out
    assert "Scholarship: ELIGIBLE" in out


def test_invalid_inputs_retry_and_recover(monkeypatch, capsys):
    clean = load_module(CLEAN_PATH, "clean_code")
    inputs = [
        "0", "11", "abc", "1",          # student count retries
        "", "   ", "Asha",              # name retries
        "-1", "101", "xyz", "80",       # Math retries
        "70", "90",                     # Science & English
        "-5", "105", "bad", "80",       # attendance retries
    ]
    out = run_program(clean, monkeypatch, capsys, inputs)

    assert "Please enter a number between 1 and 10." in out
    assert "Name cannot be empty." in out
    assert "Marks must be between 0 and 100." in out
    assert "Attendance must be between 0 and 100." in out
    assert out.count("Invalid input. Enter a whole number.") == 3
    assert "Average: 80.00" in out
    assert "Grade: B" in out
    assert "Status: PASS" in out


def test_multiple_students_class_summary_and_top_performer(monkeypatch, capsys):
    clean = load_module(CLEAN_PATH, "clean_code")
    inputs = [
        "2",
        "Ananya", "90", "92", "88", "95",
        "Ravi", "80", "30", "70", "85",
    ]
    out = run_program(clean, monkeypatch, capsys, inputs)

    assert "Total Students: 2" in out
    assert "Passed: 1" in out
    assert "Failed: 1" in out
    assert "Scholarship Eligible: 1" in out
    assert "Class Average: 75.00" in out
    assert "Top Performer: Ananya (90.00)" in out


def test_clean_code_matches_messy_code_output_exactly(monkeypatch, capsys):
    messy = load_module(MESSY_PATH, "messy_code")
    clean = load_module(CLEAN_PATH, "clean_code")
    sample_inputs = [
        "3",
        "Ananya", "90", "92", "88", "95",
        "Ravi", "80", "30", "70", "85",
        "Karthik", "35", "35", "35", "75",
    ]

    messy_out = run_program(messy, monkeypatch, capsys, sample_inputs)
    clean_out = run_program(clean, monkeypatch, capsys, sample_inputs)

    assert clean_out == messy_out


# ---------------------------------------------------------------------------
# Unit tests for extracted clean helper functions
# ---------------------------------------------------------------------------


def test_calculate_total_and_average():
    clean = load_module(CLEAN_PATH, "clean_code")
    total, average = clean.calculate_total_and_average([90, 80, 70])
    assert total == 240
    assert average == 80.0


def test_determine_grade_boundaries():
    clean = load_module(CLEAN_PATH, "clean_code")
    assert clean.determine_grade(90.0) == "A"
    assert clean.determine_grade(75.0) == "B"
    assert clean.determine_grade(60.0) == "C"
    assert clean.determine_grade(35.0) == "D"
    assert clean.determine_grade(34.9) == "F"


def test_determine_status_rules():
    clean = load_module(CLEAN_PATH, "clean_code")
    assert clean.determine_status([35, 35, 35], 75) == "PASS"
    assert clean.determine_status([34, 90, 90], 95) == "FAIL"
    assert clean.determine_status([90, 90, 90], 74) == "FAIL"


def test_determine_scholarship_rules():
    clean = load_module(CLEAN_PATH, "clean_code")
    assert clean.determine_scholarship("PASS", 85.0, 90) == "ELIGIBLE"
    assert clean.determine_scholarship("FAIL", 95.0, 95) == "NOT ELIGIBLE"
    assert clean.determine_scholarship("PASS", 84.9, 95) == "NOT ELIGIBLE"
    assert clean.determine_scholarship("PASS", 90.0, 89) == "NOT ELIGIBLE"


def test_summarize_class():
    clean = load_module(CLEAN_PATH, "clean_code")
    records = [
        {"name": "Ananya", "average": 90.0, "status": "PASS", "scholarship": "ELIGIBLE"},
        {"name": "Ravi", "average": 60.0, "status": "FAIL", "scholarship": "NOT ELIGIBLE"},
    ]
    summary = clean.summarize_class(records)
    assert summary == {
        "total_students": 2,
        "passed": 1,
        "failed": 1,
        "scholarship_eligible": 1,
        "class_average": 75.0,
        "top_name": "Ananya",
        "top_average": 90.0,
    }
