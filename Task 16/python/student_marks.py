"""Beginner-friendly Student Marks Calculator in Python."""

import math
import sys

PASS_MARK = 35.0
MIN_MARK = 0.0
MAX_MARK = 100.0
SUBJECT_COUNT = 3


def validate_name(raw_name: str) -> str:
    """Validate that the student name is not empty or whitespace-only."""
    name = raw_name.strip()
    if not name:
        raise ValueError("Error: Student name cannot be empty.")
    return name


def validate_mark(raw_mark: str, subject_number: int) -> float:
    """Convert raw text to a valid mark between 0 and 100 inclusive."""
    cleaned = raw_mark.strip()
    if not cleaned:
        raise ValueError(
            f"Error: Missing input for Subject {subject_number}. "
            "Please enter a mark between 0 and 100."
        )

    # Reject underscores (e.g. "5_0") so Python matches standard numeric validation.
    if "_" in cleaned:
        raise ValueError(
            f"Error: Invalid text input for Subject {subject_number}. "
            "Please enter a valid number."
        )

    try:
        mark = float(cleaned)
    except ValueError as exc:
        raise ValueError(
            f"Error: Invalid text input for Subject {subject_number}. "
            "Please enter a valid number."
        ) from exc

    if not math.isfinite(mark):
        raise ValueError(
            f"Error: Invalid text input for Subject {subject_number}. "
            "Please enter a valid number."
        )

    if mark < MIN_MARK or mark > MAX_MARK:
        raise ValueError(
            f"Error: Marks for Subject {subject_number} must be between 0 and 100."
        )

    return mark


def calculate_summary(marks: list[float]) -> tuple[float, float, str]:
    """Calculate total, average, and PASS/FAIL status for a list of marks."""
    total = sum(marks)
    average = total / len(marks)
    status = "PASS" if all(mark >= PASS_MARK for mark in marks) else "FAIL"
    return total, average, status


def read_input(prompt: str, missing_message: str) -> str:
    """Read one line of input and raise ValueError cleanly if EOF is reached."""
    try:
        return input(prompt)
    except EOFError as exc:
        print()
        raise ValueError(missing_message) from exc


def main() -> int:
    """Run the Student Marks Calculator CLI."""
    try:
        raw_name = read_input(
            "Enter student name: ",
            "Error: Missing input for student name.",
        )
        student_name = validate_name(raw_name)

        marks: list[float] = []
        for subject_number in range(1, SUBJECT_COUNT + 1):
            raw_mark = read_input(
                f"Enter marks for Subject {subject_number} (0-100): ",
                f"Error: Missing input for Subject {subject_number}.",
            )
            marks.append(validate_mark(raw_mark, subject_number))

        total, average, status = calculate_summary(marks)

        print("\n--- Student Marks Report ---")
        print(f"Student: {student_name}")
        print(f"Marks: {', '.join(f'{mark:.2f}' for mark in marks)}")
        print(f"Total: {total:.2f}")
        print(f"Average: {average:.2f}")
        print(f"Result: {status}")
        return 0
    except ValueError as error:
        print(error)
        return 1


if __name__ == "__main__":
    sys.exit(main())
