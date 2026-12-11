"""Core student record validation, persistence, search, and filtering."""

import json
from pathlib import Path
import re

MIN_MARK: int = 0
MAX_MARK: int = 100
PASS_MARK: int = 35
DEFAULT_SUBJECTS: tuple[str, ...] = ("Subject 1", "Subject 2", "Subject 3")
REGISTER_PATTERN = re.compile(r"^[A-Za-z0-9_-]{3,20}$")


def validate_student_fields(
    name: str,
    register_number: str,
    department: str,
    marks: list[int],
) -> tuple[str, str, str, list[int]]:
    """Validate and normalize student fields before creating a record."""
    if not isinstance(name, str):
        raise ValueError("Student name must be a string.")
    clean_name = name.strip()
    if not (2 <= len(clean_name) <= 60):
        raise ValueError("Student name must be between 2 and 60 characters.")

    if not isinstance(register_number, str):
        raise ValueError("Register number must be a string.")
    clean_reg = register_number.strip().upper()
    if not REGISTER_PATTERN.fullmatch(clean_reg):
        raise ValueError(
            "Register number must be 3-20 characters using letters, numbers, "
            "underscores, or hyphens."
        )

    if not isinstance(department, str):
        raise ValueError("Department must be a string.")
    clean_dept = department.strip()
    if not (2 <= len(clean_dept) <= 30):
        raise ValueError("Department must be between 2 and 30 characters.")

    if not isinstance(marks, (list, tuple)) or len(marks) == 0:
        raise ValueError("Marks must be a non-empty list of integers.")

    validated_marks: list[int] = []
    for mark in marks:
        if isinstance(mark, bool) or not isinstance(mark, int):
            raise ValueError("Each mark must be a whole number (integer).")
        if not (MIN_MARK <= mark <= MAX_MARK):
            raise ValueError(f"Each mark must be between {MIN_MARK} and {MAX_MARK}.")
        validated_marks.append(mark)

    return clean_name, clean_reg, clean_dept, validated_marks


def calculate_total_and_average(marks: list[int]) -> tuple[int, float]:
    """Return total marks and arithmetic average rounded to 2 decimal places."""
    if not marks:
        raise ValueError("Marks list cannot be empty.")
    total = sum(marks)
    average = round(total / len(marks), 2)
    return total, average


def determine_status(marks: list[int]) -> str:
    """Return PASS only when every mark is at least 35; otherwise FAIL."""
    if not marks:
        raise ValueError("Marks list cannot be empty.")
    if all(mark >= PASS_MARK for mark in marks):
        return "PASS"
    return "FAIL"


def create_student_record(
    name: str,
    register_number: str,
    department: str,
    marks: list[int],
) -> dict:
    """Validate inputs and construct a complete student record dictionary."""
    clean_name, clean_reg, clean_dept, clean_marks = validate_student_fields(
        name, register_number, department, marks
    )
    total, average = calculate_total_and_average(clean_marks)
    status = determine_status(clean_marks)
    return {
        "name": clean_name,
        "register_number": clean_reg,
        "department": clean_dept,
        "marks": clean_marks,
        "total": total,
        "average": average,
        "status": status,
    }


def add_student(
    records: list[dict],
    name: str,
    register_number: str,
    department: str,
    marks: list[int],
) -> dict:
    """Validate, enforce unique register number, append, and return the record."""
    new_record = create_student_record(name, register_number, department, marks)
    if any(
        existing["register_number"].upper() == new_record["register_number"]
        for existing in records
    ):
        raise ValueError(
            f"Register number '{new_record['register_number']}' already exists."
        )
    records.append(new_record)
    return new_record


def load_students(filepath: Path | str) -> list[dict]:
    """Load student records from a JSON file, returning [] if not found."""
    path = Path(filepath)
    if not path.exists():
        return []
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
    except json.JSONDecodeError as exc:
        raise ValueError(f"Invalid JSON in student data file: {path}") from exc
    if not isinstance(data, list) or any(not isinstance(item, dict) for item in data):
        raise ValueError("Student data file must contain a JSON list of records.")
    return data


def save_students(filepath: Path | str, records: list[dict]) -> None:
    """Persist student records to a JSON file using UTF-8 encoding."""
    path = Path(filepath)
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(records, indent=2), encoding="utf-8")


def search_students(records: list[dict], search_term: str) -> list[dict]:
    """Search records by case-insensitive substring in name or register_number."""
    if not isinstance(search_term, str):
        raise ValueError("Search term must be a string.")
    query = search_term.strip().lower()
    if not query:
        return list(records)
    return [
        record
        for record in records
        if query in record["name"].lower()
        or query in record["register_number"].lower()
    ]


def filter_by_department(records: list[dict], department: str) -> list[dict]:
    """Filter records matching department (case-insensitive); empty/ALL keeps all."""
    if not isinstance(department, str):
        raise ValueError("Department filter must be a string.")
    dept = department.strip().lower()
    if not dept or dept == "all":
        return list(records)
    return [
        record
        for record in records
        if record["department"].strip().lower() == dept
    ]


def filter_by_status(records: list[dict], status: str) -> list[dict]:
    """Filter records by PASS or FAIL status (case-insensitive); empty/ALL keeps all."""
    if not isinstance(status, str):
        raise ValueError("Status filter must be a string.")
    normalized = status.strip().upper()
    if not normalized or normalized == "ALL":
        return list(records)
    if normalized not in {"PASS", "FAIL"}:
        raise ValueError("Status filter must be 'PASS', 'FAIL', or 'ALL'.")
    return [record for record in records if record["status"] == normalized]


def query_students(
    records: list[dict],
    search_term: str = "",
    department: str = "",
    status: str = "",
) -> list[dict]:
    """Apply search term, department filter, and status filter with AND logic."""
    results = search_students(records, search_term)
    results = filter_by_department(results, department)
    results = filter_by_status(results, status)
    return results
