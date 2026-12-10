"""Refactored student term performance and scholarship calculator."""

SUBJECTS = ("Math", "Science", "English")
MIN_PASS_MARK = 35
MIN_PASS_ATTENDANCE = 75
SCHOLARSHIP_MIN_AVERAGE = 85
SCHOLARSHIP_MIN_ATTENDANCE = 90
GRADE_THRESHOLDS = (
    (90, "A"),
    (75, "B"),
    (60, "C"),
    (35, "D"),
)


def get_non_empty_text(prompt: str, error_message: str = "Name cannot be empty.") -> str:
    """Prompt until a non-empty trimmed string is entered."""
    while True:
        value = input(prompt).strip()
        if value:
            return value
        print(error_message)


def get_valid_int(
    prompt: str,
    min_value: int,
    max_value: int,
    range_error: str,
) -> int:
    """Prompt until a whole number within [min_value, max_value] is entered."""
    while True:
        try:
            value = int(input(prompt))
        except ValueError:
            print("Invalid input. Enter a whole number.")
            continue

        if min_value <= value <= max_value:
            return value
        print(range_error)


def calculate_total_and_average(marks: list[int]) -> tuple[int, float]:
    """Return the sum and arithmetic mean of subject marks."""
    total = sum(marks)
    return total, total / len(marks)


def determine_grade(average: float) -> str:
    """Map an average score to its letter grade."""
    for minimum, grade in GRADE_THRESHOLDS:
        if average >= minimum:
            return grade
    return "F"


def determine_status(marks: list[int], attendance: int) -> str:
    """Return PASS only when every subject >= 35 and attendance >= 75%."""
    if all(mark >= MIN_PASS_MARK for mark in marks) and attendance >= MIN_PASS_ATTENDANCE:
        return "PASS"
    return "FAIL"


def determine_scholarship(status: str, average: float, attendance: int) -> str:
    """Return ELIGIBLE when passing with >= 85 average and >= 90% attendance."""
    if (
        status == "PASS"
        and average >= SCHOLARSHIP_MIN_AVERAGE
        and attendance >= SCHOLARSHIP_MIN_ATTENDANCE
    ):
        return "ELIGIBLE"
    return "NOT ELIGIBLE"


def collect_student_record(student_number: int) -> dict:
    """Prompt for one student's inputs and return their computed report record."""
    print(f"\n--- Student {student_number} ---")
    student_name = get_non_empty_text("Enter student name: ", "Name cannot be empty.")
    marks = [
        get_valid_int(f"Enter {subject} marks (0-100): ", 0, 100, "Marks must be between 0 and 100.")
        for subject in SUBJECTS
    ]
    attendance = get_valid_int(
        "Enter attendance percentage (0-100): ",
        0,
        100,
        "Attendance must be between 0 and 100.",
    )

    total, average = calculate_total_and_average(marks)
    grade = determine_grade(average)
    status = determine_status(marks, attendance)
    scholarship = determine_scholarship(status, average, attendance)

    return {
        "name": student_name,
        "marks": marks,
        "attendance": attendance,
        "total": total,
        "average": average,
        "grade": grade,
        "status": status,
        "scholarship": scholarship,
    }


def print_student_report(record: dict) -> None:
    """Display the formatted term report for a single student."""
    print(f"Report for {record['name']}:")
    print(f"  Total: {record['total']}/300")
    print(f"  Average: {record['average']:.2f}")
    print(f"  Grade: {record['grade']}")
    print(f"  Attendance: {record['attendance']}%")
    print(f"  Status: {record['status']}")
    print(f"  Scholarship: {record['scholarship']}")


def summarize_class(records: list[dict]) -> dict:
    """Compute aggregate statistics across all student records."""
    passed_count = sum(1 for r in records if r["status"] == "PASS")
    failed_count = len(records) - passed_count
    scholarship_count = sum(1 for r in records if r["scholarship"] == "ELIGIBLE")
    class_average = sum(r["average"] for r in records) / len(records)

    top_record = records[0]
    for record in records[1:]:
        if record["average"] > top_record["average"]:
            top_record = record

    return {
        "total_students": len(records),
        "passed": passed_count,
        "failed": failed_count,
        "scholarship_eligible": scholarship_count,
        "class_average": class_average,
        "top_name": top_record["name"],
        "top_average": top_record["average"],
    }


def print_class_summary(summary: dict) -> None:
    """Display overall class statistics."""
    print("\n=== Class Summary ===")
    print(f"Total Students: {summary['total_students']}")
    print(f"Passed: {summary['passed']}")
    print(f"Failed: {summary['failed']}")
    print(f"Scholarship Eligible: {summary['scholarship_eligible']}")
    print(f"Class Average: {summary['class_average']:.2f}")
    print(f"Top Performer: {summary['top_name']} ({summary['top_average']:.2f})")


def main() -> None:
    """Run the interactive Student Term Report System."""
    print("=== Student Term Report System ===")
    student_count = get_valid_int(
        "Enter number of students (1-10): ",
        1,
        10,
        "Please enter a number between 1 and 10.",
    )

    records = []
    for student_number in range(1, student_count + 1):
        record = collect_student_record(student_number)
        records.append(record)
        print_student_report(record)

    summary = summarize_class(records)
    print_class_summary(summary)


if __name__ == "__main__":
    main()
