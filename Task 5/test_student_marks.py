"""Pytest suite for Task 5 using the actual get_mark() function and student_marks.py script."""

import ast
from pathlib import Path
import runpy

SOURCE_PATH = Path(__file__).with_name("student_marks.py")


def load_get_mark():
    """Load only get_mark() from student_marks.py without running top-level input()."""
    source = SOURCE_PATH.read_text(encoding="utf-8")
    tree = ast.parse(source, filename=str(SOURCE_PATH))
    func_nodes = [
        node
        for node in tree.body
        if isinstance(node, ast.FunctionDef) and node.name == "get_mark"
    ]
    if not func_nodes:
        raise LookupError("get_mark() was not found in student_marks.py")
    module = ast.Module(body=func_nodes, type_ignores=[])
    namespace = {}
    exec(compile(module, str(SOURCE_PATH), "exec"), namespace)
    return namespace["get_mark"]


def run_student_marks_script(monkeypatch, inputs):
    """Run student_marks.py end-to-end with mocked keyboard input."""
    values = iter(inputs)
    monkeypatch.setattr("builtins.input", lambda _prompt="": next(values))
    return runpy.run_path(str(SOURCE_PATH), run_name="__main__")


# ---------------------------------------------------------------------------
# Unit tests for get_mark(subject_name)
# ---------------------------------------------------------------------------


def test_get_mark_valid_middle_value(monkeypatch):
    get_mark = load_get_mark()
    prompts = []
    values = iter(["75"])

    def fake_input(prompt=""):
        prompts.append(prompt)
        return next(values)

    monkeypatch.setattr("builtins.input", fake_input)

    assert get_mark("Subject 1") == 75
    assert prompts == ["Enter marks for Subject 1 (0-100): "]


def test_get_mark_accepts_zero_boundary(monkeypatch):
    get_mark = load_get_mark()
    values = iter(["0"])
    monkeypatch.setattr("builtins.input", lambda _prompt="": next(values))

    assert get_mark("Subject 1") == 0


def test_get_mark_accepts_100_boundary(monkeypatch):
    get_mark = load_get_mark()
    values = iter(["100"])
    monkeypatch.setattr("builtins.input", lambda _prompt="": next(values))

    assert get_mark("Subject 2") == 100


def test_get_mark_accepts_exact_pass_mark_35(monkeypatch):
    get_mark = load_get_mark()
    values = iter(["35"])
    monkeypatch.setattr("builtins.input", lambda _prompt="": next(values))

    assert get_mark("Subject 1") == 35


def test_get_mark_accepts_mark_below_35(monkeypatch):
    get_mark = load_get_mark()
    values = iter(["34"])
    monkeypatch.setattr("builtins.input", lambda _prompt="": next(values))

    assert get_mark("Subject 1") == 34


def test_get_mark_rejects_negative_mark_then_accepts_valid(monkeypatch, capsys):
    get_mark = load_get_mark()
    values = iter(["-1", "50"])
    monkeypatch.setattr("builtins.input", lambda _prompt="": next(values))

    assert get_mark("Subject 1") == 50
    captured = capsys.readouterr().out
    assert "Marks must be between 0 and 100. Please try again." in captured


def test_get_mark_rejects_mark_above_100_then_accepts_valid(monkeypatch, capsys):
    get_mark = load_get_mark()
    values = iter(["101", "88"])
    monkeypatch.setattr("builtins.input", lambda _prompt="": next(values))

    assert get_mark("Subject 2") == 88
    captured = capsys.readouterr().out
    assert "Marks must be between 0 and 100. Please try again." in captured


def test_get_mark_rejects_non_numeric_text_then_accepts_valid(monkeypatch, capsys):
    get_mark = load_get_mark()
    values = iter(["abc", "60"])
    monkeypatch.setattr("builtins.input", lambda _prompt="": next(values))

    assert get_mark("Subject 3") == 60
    captured = capsys.readouterr().out
    assert "Please enter a whole number." in captured


def test_get_mark_rejects_decimal_input_then_accepts_valid(monkeypatch, capsys):
    get_mark = load_get_mark()
    values = iter(["75.5", "75"])
    monkeypatch.setattr("builtins.input", lambda _prompt="": next(values))

    assert get_mark("Subject 1") == 75
    captured = capsys.readouterr().out
    assert "Please enter a whole number." in captured


def test_get_mark_rejects_empty_and_blank_then_accepts_valid(monkeypatch, capsys):
    get_mark = load_get_mark()
    values = iter(["", "   ", "42"])
    monkeypatch.setattr("builtins.input", lambda _prompt="": next(values))

    assert get_mark("Subject 1") == 42
    captured = capsys.readouterr().out
    assert captured.count("Please enter a whole number.") == 2


def test_get_mark_accepts_whitespace_padded_integer(monkeypatch):
    get_mark = load_get_mark()
    values = iter([" 90 "])
    monkeypatch.setattr("builtins.input", lambda _prompt="": next(values))

    assert get_mark("Subject 1") == 90


def test_get_mark_recovers_from_multiple_invalid_inputs(monkeypatch, capsys):
    get_mark = load_get_mark()
    values = iter(["-10", "150", "xyz", "0"])
    monkeypatch.setattr("builtins.input", lambda _prompt="": next(values))

    assert get_mark("Subject 1") == 0
    captured = capsys.readouterr().out
    assert captured.count("Marks must be between 0 and 100. Please try again.") == 2
    assert captured.count("Please enter a whole number.") == 1


# ---------------------------------------------------------------------------
# End-to-end edge case tests for student_marks.py
# ---------------------------------------------------------------------------


def test_all_marks_zero_fails(monkeypatch, capsys):
    ns = run_student_marks_script(monkeypatch, ["Asha", "0", "0", "0"])
    output = capsys.readouterr().out

    assert ns["total_marks"] == 0
    assert ns["average_marks"] == 0.0
    assert ns["result"] == "FAIL"
    assert "Total marks: 0" in output
    assert "Average marks: 0.00" in output
    assert "Result: FAIL" in output


def test_all_marks_100_passes(monkeypatch, capsys):
    ns = run_student_marks_script(monkeypatch, ["Vikram", "100", "100", "100"])
    output = capsys.readouterr().out

    assert ns["total_marks"] == 300
    assert ns["average_marks"] == 100.0
    assert ns["result"] == "PASS"
    assert "Total marks: 300" in output
    assert "Average marks: 100.00" in output
    assert "Result: PASS" in output


def test_all_marks_exactly_35_passes(monkeypatch, capsys):
    ns = run_student_marks_script(monkeypatch, ["Karthik", "35", "35", "35"])
    output = capsys.readouterr().out

    assert ns["total_marks"] == 105
    assert ns["average_marks"] == 35.0
    assert ns["result"] == "PASS"
    assert "Total marks: 105" in output
    assert "Average marks: 35.00" in output
    assert "Result: PASS" in output


def test_mark_below_35_fails_even_with_high_average(monkeypatch, capsys):
    ns = run_student_marks_script(monkeypatch, ["Meena", "95", "34", "95"])
    output = capsys.readouterr().out

    assert ns["total_marks"] == 224
    assert ns["result"] == "FAIL"
    assert "Total marks: 224" in output
    assert "Average marks: 74.67" in output
    assert "Result: FAIL" in output


def test_script_recovers_from_negative_and_above_100_marks(monkeypatch, capsys):
    ns = run_student_marks_script(
        monkeypatch, ["Deepak", "-5", "105", "40", "50", "60"]
    )
    output = capsys.readouterr().out

    assert output.count("Marks must be between 0 and 100. Please try again.") == 2
    assert ns["total_marks"] == 150
    assert ns["average_marks"] == 50.0
    assert ns["result"] == "PASS"
    assert "Result: PASS" in output
