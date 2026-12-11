"""Pytest unit and CLI tests for Task 12 Student Grade Calculator."""

import importlib.util
from pathlib import Path

GRADE_CALC_PATH = Path(__file__).resolve().parent.parent / "grade_calculator.py"


def load_grade_calculator():
    spec = importlib.util.spec_from_file_location("grade_calculator", GRADE_CALC_PATH)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def test_calculate_total_and_average():
    gc = load_grade_calculator()
    total, average = gc.calculate_total_and_average([80, 75, 90])
    assert total == 245
    assert round(average, 2) == 81.67


def test_determine_result_passes_at_35_boundary():
    gc = load_grade_calculator()
    assert gc.determine_result([35, 35, 35]) == "PASS"


def test_determine_result_fails_when_one_mark_below_35():
    gc = load_grade_calculator()
    assert gc.determine_result([95, 34, 95]) == "FAIL"


def test_determine_result_all_zero_and_all_100():
    gc = load_grade_calculator()
    assert gc.determine_result([0, 0, 0]) == "FAIL"
    assert gc.determine_result([100, 100, 100]) == "PASS"


def test_get_mark_accepts_boundaries_0_and_100(monkeypatch):
    gc = load_grade_calculator()
    values = iter(["0", "100"])
    monkeypatch.setattr("builtins.input", lambda _prompt="": next(values))

    assert gc.get_mark("Subject 1") == 0
    assert gc.get_mark("Subject 2") == 100


def test_get_mark_rejects_invalid_inputs_and_recovers(monkeypatch, capsys):
    gc = load_grade_calculator()
    values = iter(["-1", "101", "abc", "50"])
    monkeypatch.setattr("builtins.input", lambda _prompt="": next(values))

    assert gc.get_mark("Subject 1") == 50
    out = capsys.readouterr().out
    assert out.count("Marks must be between 0 and 100. Please try again.") == 2
    assert "Please enter a whole number." in out


def test_get_student_name_rejects_empty_input(monkeypatch, capsys):
    gc = load_grade_calculator()
    values = iter(["", "   ", "Ananya"])
    monkeypatch.setattr("builtins.input", lambda _prompt="": next(values))

    assert gc.get_student_name() == "Ananya"
    out = capsys.readouterr().out
    assert out.count("Student name cannot be empty.") == 2


def test_main_end_to_end_pass_output(monkeypatch, capsys):
    gc = load_grade_calculator()
    values = iter(["Ananya", "80", "75", "90"])
    monkeypatch.setattr("builtins.input", lambda _prompt="": next(values))

    gc.main()
    out = capsys.readouterr().out

    assert "Student: Ananya" in out
    assert "Marks: 80, 75, 90" in out
    assert "Total: 245/300" in out
    assert "Average: 81.67" in out
    assert "Result: PASS" in out


def test_main_end_to_end_fail_output(monkeypatch, capsys):
    gc = load_grade_calculator()
    values = iter(["Ravi", "85", "34", "90"])
    monkeypatch.setattr("builtins.input", lambda _prompt="": next(values))

    gc.main()
    out = capsys.readouterr().out

    assert "Student: Ravi" in out
    assert "Total: 209/300" in out
    assert "Average: 69.67" in out
    assert "Result: FAIL" in out
