"""Unit tests for Task 13 student_manager module."""

import copy
import importlib.util
from pathlib import Path
import pytest

MANAGER_PATH = Path(__file__).resolve().parent.parent / "student_manager.py"


def load_manager():
    spec = importlib.util.spec_from_file_location("student_manager", MANAGER_PATH)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def sample_records(sm):
    records = []
    sm.add_student(records, "Ananya R", "cs202601", "CSE", [85, 78, 92])
    sm.add_student(records, "Ravi K", "cs202602", "CSE", [95, 34, 95])
    sm.add_student(records, "Meena S", "ec202601", "ECE", [35, 35, 35])
    sm.add_student(records, "Karthik M", "it202601", "IT", [0, 100, 50])
    return records


# ---------------------------------------------------------------------------
# Student creation, duplicate prevention, and validation
# ---------------------------------------------------------------------------


def test_add_valid_student_normalizes_and_computes_fields():
    sm = load_manager()
    records = []
    rec = sm.add_student(records, "  Ananya R  ", " cs202601 ", " CSE ", [85, 78, 92])

    assert len(records) == 1
    assert rec == {
        "name": "Ananya R",
        "register_number": "CS202601",
        "department": "CSE",
        "marks": [85, 78, 92],
        "total": 255,
        "average": 85.0,
        "status": "PASS",
    }


def test_duplicate_register_number_rejected_case_insensitively():
    sm = load_manager()
    records = []
    sm.add_student(records, "Ananya R", "CS202601", "CSE", [80, 80, 80])

    with pytest.raises(ValueError, match="already exists"):
        sm.add_student(records, "Another Student", "cs202601", "ECE", [70, 70, 70])
    assert len(records) == 1


@pytest.mark.parametrize("bad_name", ["", "   ", "A", "A" * 61, 123])
def test_invalid_name_rejected(bad_name):
    sm = load_manager()
    with pytest.raises(ValueError):
        sm.create_student_record(bad_name, "CS202601", "CSE", [50, 60, 70])


@pytest.mark.parametrize("bad_reg", ["", "  ", "AB", "CS 2026", "CS@2026", "R" * 21])
def test_invalid_register_number_rejected(bad_reg):
    sm = load_manager()
    with pytest.raises(ValueError):
        sm.create_student_record("Ananya", bad_reg, "CSE", [50, 60, 70])


@pytest.mark.parametrize("bad_dept", ["", " ", "X", "D" * 31])
def test_invalid_department_rejected(bad_dept):
    sm = load_manager()
    with pytest.raises(ValueError):
        sm.create_student_record("Ananya", "CS202601", bad_dept, [50, 60, 70])


@pytest.mark.parametrize(
    "bad_marks",
    [
        [],
        [-1, 50, 50],
        [50, 101, 50],
        [True, 50, 50],
        [85.5, 50, 50],
        ["85", 50, 50],
    ],
)
def test_invalid_marks_rejected(bad_marks):
    sm = load_manager()
    with pytest.raises(ValueError):
        sm.create_student_record("Ananya", "CS202601", "CSE", bad_marks)


# ---------------------------------------------------------------------------
# PASS/FAIL boundary and calculation checks
# ---------------------------------------------------------------------------


def test_pass_fail_boundaries():
    sm = load_manager()
    assert sm.determine_status([35, 35, 35]) == "PASS"
    assert sm.determine_status([100, 100, 100]) == "PASS"
    assert sm.determine_status([95, 34, 95]) == "FAIL"
    assert sm.determine_status([0, 0, 0]) == "FAIL"


def test_empty_marks_calculations_raise():
    sm = load_manager()
    with pytest.raises(ValueError):
        sm.calculate_total_and_average([])
    with pytest.raises(ValueError):
        sm.determine_status([])


# ---------------------------------------------------------------------------
# Persistence (JSON save and load)
# ---------------------------------------------------------------------------


def test_load_missing_file_returns_empty_list(tmp_path):
    sm = load_manager()
    assert sm.load_students(tmp_path / "missing.json") == []


def test_save_and_load_round_trip(tmp_path):
    sm = load_manager()
    records = sample_records(sm)
    data_file = tmp_path / "data" / "students.json"

    sm.save_students(data_file, records)
    loaded = sm.load_students(data_file)
    assert loaded == records


def test_load_invalid_json_raises_value_error(tmp_path):
    sm = load_manager()
    bad_file = tmp_path / "bad.json"
    bad_file.write_text("{not valid json", encoding="utf-8")

    with pytest.raises(ValueError):
        sm.load_students(bad_file)


def test_load_non_dict_elements_raises_value_error(tmp_path):
    sm = load_manager()
    bad_list = tmp_path / "bad_list.json"
    bad_list.write_text('["not a dict"]', encoding="utf-8")

    with pytest.raises(ValueError):
        sm.load_students(bad_list)


def test_non_string_query_inputs_raise_value_error():
    sm = load_manager()
    records = sample_records(sm)
    with pytest.raises(ValueError):
        sm.search_students(records, None)
    with pytest.raises(ValueError):
        sm.filter_by_department(records, None)
    with pytest.raises(ValueError):
        sm.filter_by_status(records, None)


# ---------------------------------------------------------------------------
# Search, filters, and combined AND querying
# ---------------------------------------------------------------------------


def test_search_by_name_and_register_number():
    sm = load_manager()
    records = sample_records(sm)

    by_name = sm.search_students(records, "ananya")
    assert [r["register_number"] for r in by_name] == ["CS202601"]

    by_full_name = sm.search_students(records, "ANANYA R")
    assert [r["register_number"] for r in by_full_name] == ["CS202601"]

    by_reg = sm.search_students(records, "eC2026")
    assert [r["name"] for r in by_reg] == ["Meena S"]

    all_recs = sm.search_students(records, "   ")
    assert len(all_recs) == 4


def test_filter_by_department_case_insensitive():
    sm = load_manager()
    records = sample_records(sm)

    cse = sm.filter_by_department(records, "cse")
    assert [r["register_number"] for r in cse] == ["CS202601", "CS202602"]
    assert sm.filter_by_department(records, "") == records
    assert len(sm.filter_by_department(records, "ALL")) == 4
    assert sm.filter_by_department(records, "MECH") == []


def test_filter_by_status_and_invalid_status():
    sm = load_manager()
    records = sample_records(sm)

    passed = sm.filter_by_status(records, "pass")
    assert [r["name"] for r in passed] == ["Ananya R", "Meena S"]

    failed = sm.filter_by_status(records, "FAIL")
    assert [r["name"] for r in failed] == ["Ravi K", "Karthik M"]
    assert sm.filter_by_status(records, "") == records
    assert sm.filter_by_status(records, " all ") == records

    with pytest.raises(ValueError):
        sm.filter_by_status(records, "PENDING")


def test_combined_query_students_uses_and_logic_and_does_not_mutate():
    sm = load_manager()
    records = sample_records(sm)
    snapshot = copy.deepcopy(records)

    # CSE + PASS -> Ananya R only (Ravi K is CSE but FAIL; Meena S is PASS but ECE)
    cse_pass = sm.query_students(records, department="cse", status="pass")
    assert [r["name"] for r in cse_pass] == ["Ananya R"]

    # Search "2026" + department "CSE" + status "FAIL" -> Ravi K
    cse_fail_search = sm.query_students(
        records, search_term="2026", department="CSE", status="FAIL"
    )
    assert [r["name"] for r in cse_fail_search] == ["Ravi K"]

    # Conflicting filters -> empty
    assert sm.query_students(records, search_term="Meena", department="CSE") == []
    assert records == snapshot


def test_unicode_student_data_round_trips_through_json(tmp_path):
    sm = load_manager()
    records = []
    sm.add_student(records, "Mēna S", "CS202612", "CSE", [80, 81, 82])
    data_file = tmp_path / "students.json"

    sm.save_students(data_file, records)

    assert sm.load_students(data_file) == records
