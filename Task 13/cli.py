"""Interactive CLI for the Task 13 Student Management Application."""

from pathlib import Path
import sys

_HERE = Path(__file__).resolve().parent
if str(_HERE) not in sys.path:
    sys.path.insert(0, str(_HERE))

import student_manager as sm

DEFAULT_DATA_FILE = _HERE / "students.json"


def format_students_table(records: list[dict]) -> str:
    """Format student records as a readable text table."""
    if not records:
        return "No matching student records found."

    lines = [
        "Reg No     | Name                 | Dept   | Marks         | Total | Avg    | Status",
        "-" * 84,
    ]
    for rec in records:
        marks_str = ", ".join(str(m) for m in rec["marks"])
        lines.append(
            f"{rec['register_number']:<10} | "
            f"{rec['name']:<20} | "
            f"{rec['department']:<6} | "
            f"{marks_str:<13} | "
            f"{rec['total']:>5} | "
            f"{rec['average']:>6.2f} | "
            f"{rec['status']}"
        )
    return "\n".join(lines)


def prompt_mark(subject_name: str) -> int:
    """Prompt until a valid whole-number mark between 0 and 100 is entered."""
    while True:
        raw = input(f"Enter marks for {subject_name} (0-100): ")
        try:
            mark = int(raw)
        except ValueError:
            print("Please enter a whole number.")
            continue

        if sm.MIN_MARK <= mark <= sm.MAX_MARK:
            return mark
        print(f"Marks must be between {sm.MIN_MARK} and {sm.MAX_MARK}.")


def handle_add_student(records: list[dict], data_path: Path) -> None:
    """Collect inputs for a new student, validate, and save to JSON."""
    name = input("Enter student name: ")
    register_number = input("Enter register number: ")
    department = input("Enter department: ")
    marks = [prompt_mark(subject) for subject in sm.DEFAULT_SUBJECTS]

    try:
        record = sm.add_student(records, name, register_number, department, marks)
        sm.save_students(data_path, records)
    except ValueError as exc:
        print(f"Error: {exc}")
        return

    print(
        f"Added {record['name']} ({record['register_number']}) - "
        f"Total: {record['total']}, Average: {record['average']:.2f}, Status: {record['status']}"
    )


def handle_search_and_filter(records: list[dict]) -> None:
    """Prompt for search/filter criteria and display matching students."""
    search_term = input("Search name or register number (Enter for all): ")
    department = input("Filter by department (Enter or ALL for all): ")
    status = input("Filter by status PASS/FAIL (Enter or ALL for all): ")

    try:
        matches = sm.query_students(
            records,
            search_term=search_term,
            department=department,
            status=status,
        )
    except ValueError as exc:
        print(f"Error: {exc}")
        return

    print("\n" + format_students_table(matches))


def main(data_file: Path | str | None = None) -> None:
    """Run the interactive Student Management CLI menu."""
    data_path = Path(data_file) if data_file is not None else DEFAULT_DATA_FILE
    try:
        records = sm.load_students(data_path)
    except ValueError as exc:
        print(f"Error loading data file: {exc}")
        return

    while True:
        print("\n=== Student Management System ===")
        print("1. Add student record")
        print("2. Display all student records")
        print("3. Search and filter students")
        print("4. Exit")

        choice = input("Choose an option (1-4): ").strip()
        if choice == "1":
            handle_add_student(records, data_path)
        elif choice == "2":
            print("\n" + format_students_table(records))
        elif choice == "3":
            handle_search_and_filter(records)
        elif choice == "4":
            print("Goodbye.")
            break
        else:
            print("Invalid choice. Please enter 1, 2, 3, or 4.")


if __name__ == "__main__":
    main()
