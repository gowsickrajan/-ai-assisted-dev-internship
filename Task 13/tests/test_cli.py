"""CLI integration tests for Task 13 Student Management Application."""

import importlib.util
from pathlib import Path

CLI_PATH = Path(__file__).resolve().parent.parent / "cli.py"
MANAGER_PATH = Path(__file__).resolve().parent.parent / "student_manager.py"


def load_cli():
    spec = importlib.util.spec_from_file_location("cli", CLI_PATH)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def load_manager():
    spec = importlib.util.spec_from_file_location("student_manager", MANAGER_PATH)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def test_format_students_table_empty_and_populated():
    cli = load_cli()
    sm = load_manager()

    assert cli.format_students_table([]) == "No matching student records found."

    records = []
    sm.add_student(records, "Ananya R", "CS202601", "CSE", [85, 78, 92])
    table = cli.format_students_table(records)
    assert "CS202601" in table
    assert "Ananya R" in table
    assert "CSE" in table
    assert "255" in table
    assert "85.00" in table
    assert "PASS" in table


def test_cli_add_display_and_persist_student(tmp_path, monkeypatch, capsys):
    cli = load_cli()
    sm = load_manager()
    data_file = tmp_path / "students.json"

    inputs = iter([
        "1", "Ananya R", "cs202601", "CSE", "85", "78", "92",
        "2",
        "4",
    ])
    monkeypatch.setattr("builtins.input", lambda _prompt="": next(inputs))

    cli.main(data_file=data_file)
    out = capsys.readouterr().out

    assert "Added Ananya R (CS202601) - Total: 255, Average: 85.00, Status: PASS" in out
    assert "CS202601" in out
    assert "Goodbye." in out

    saved = sm.load_students(data_file)
    assert len(saved) == 1
    assert saved[0]["register_number"] == "CS202601"


def test_cli_duplicate_register_number_shows_error(tmp_path, monkeypatch, capsys):
    cli = load_cli()
    sm = load_manager()
    data_file = tmp_path / "students.json"
    existing = []
    sm.add_student(existing, "Ananya R", "CS202601", "CSE", [80, 80, 80])
    sm.save_students(data_file, existing)

    inputs = iter([
        "1", "Other Student", "cs202601", "ECE", "70", "70", "70",
        "4",
    ])
    monkeypatch.setattr("builtins.input", lambda _prompt="": next(inputs))

    cli.main(data_file=data_file)
    out = capsys.readouterr().out

    assert "Error: Register number 'CS202601' already exists." in out
    assert len(sm.load_students(data_file)) == 1


def test_cli_mark_validation_recovers_from_bad_inputs(tmp_path, monkeypatch, capsys):
    cli = load_cli()
    data_file = tmp_path / "students.json"

    inputs = iter([
        "1", "Ravi K", "cs202602", "CSE",
        "abc", "-5", "105", "40", "50", "60",
        "4",
    ])
    monkeypatch.setattr("builtins.input", lambda _prompt="": next(inputs))

    cli.main(data_file=data_file)
    out = capsys.readouterr().out

    assert "Please enter a whole number." in out
    assert out.count("Marks must be between 0 and 100.") == 2
    assert "Added Ravi K (CS202602) - Total: 150, Average: 50.00, Status: PASS" in out


def test_cli_search_and_combined_filters(tmp_path, monkeypatch, capsys):
    cli = load_cli()
    sm = load_manager()
    data_file = tmp_path / "students.json"

    records = []
    sm.add_student(records, "Ananya R", "CS202601", "CSE", [85, 78, 92])
    sm.add_student(records, "Ravi K", "CS202602", "CSE", [95, 34, 95])
    sm.add_student(records, "Meena S", "EC202601", "ECE", [35, 35, 35])
    sm.save_students(data_file, records)

    inputs = iter([
        "3", "2026", "cse", "fail",   # Combined AND: matches only Ravi K
        "3", "", "", "MAYBE",         # Invalid status filter handled cleanly
        "4",
    ])
    monkeypatch.setattr("builtins.input", lambda _prompt="": next(inputs))

    cli.main(data_file=data_file)
    out = capsys.readouterr().out

    assert "Ravi K" in out
    assert "Ananya R" not in out
    assert "Meena S" not in out
    assert "Error: Status filter must be 'PASS', 'FAIL', or 'ALL'." in out


def test_cli_search_with_no_matches_shows_friendly_message(
    tmp_path, monkeypatch, capsys
):
    cli = load_cli()
    sm = load_manager()
    data_file = tmp_path / "students.json"
    records = []
    sm.add_student(records, "Ananya R", "CS202601", "CSE", [85, 78, 92])
    sm.save_students(data_file, records)

    inputs = iter(["3", "unknown student", "", "", "4"])
    monkeypatch.setattr("builtins.input", lambda _prompt="": next(inputs))

    cli.main(data_file=data_file)
    out = capsys.readouterr().out

    assert "No matching student records found." in out
    assert "Ananya R" not in out


def test_cli_invalid_menu_choice_recovers(tmp_path, monkeypatch, capsys):
    cli = load_cli()
    data_file = tmp_path / "students.json"

    inputs = iter(["9", "4"])
    monkeypatch.setattr("builtins.input", lambda _prompt="": next(inputs))

    cli.main(data_file=data_file)
    out = capsys.readouterr().out

    assert "Invalid choice. Please enter 1, 2, 3, or 4." in out
    assert "Goodbye." in out
