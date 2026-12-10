"""Student Term Performance and Scholarship Calculator.

Interactive console application that collects student marks and attendance,
computes totals, averages, letter grades, pass/fail status, and scholarship
eligibility, and prints both per-student reports and a class summary.

This module uses only the Python standard library.
"""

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
    """Prompt the user repeatedly until a non-empty string is entered.

    Leading and trailing whitespace is stripped from the entered text before
    checking whether it is empty.

    Args:
        prompt (str): The prompt text displayed to the user.
        error_message (str, optional): Message printed when the trimmed input
            is empty. Defaults to ``"Name cannot be empty."``.

    Returns:
        str: The non-empty, whitespace-trimmed text entered by the user.

    Raises:
        EOFError: If standard input reaches end-of-file while prompting.

    Example:
        >>> # When user enters "" then "  Ananya  ":
        >>> # returns "Ananya"
    """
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
    """Prompt until a whole number within ``[min_value, max_value]`` is entered.

    Non-integer inputs (such as text or decimals) print
    ``"Invalid input. Enter a whole number."`` and re-prompt. Integers outside
    the inclusive range print ``range_error`` and re-prompt.

    Args:
        prompt (str): The prompt text displayed to the user.
        min_value (int): Minimum accepted integer value (inclusive).
        max_value (int): Maximum accepted integer value (inclusive).
        range_error (str): Error message printed when the integer falls outside
            ``[min_value, max_value]``.

    Returns:
        int: A validated integer satisfying ``min_value <= value <= max_value``.

    Raises:
        EOFError: If standard input reaches end-of-file while prompting.
    """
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
    """Calculate the total sum and arithmetic mean of subject marks.

    Args:
        marks (list[int]): Non-empty list of integer subject marks.

    Returns:
        tuple[int, float]: A 2-tuple ``(total, average)`` where ``total`` is
        the sum of all marks and ``average`` is ``total / len(marks)``.

    Raises:
        ZeroDivisionError: If ``marks`` is empty.

    Example:
        >>> calculate_total_and_average([90, 80, 70])
        (240, 80.0)
    """
    total = sum(marks)
    return total, total / len(marks)


def determine_grade(average: float) -> str:
    """Map an average score to a letter grade using ``GRADE_THRESHOLDS``.

    Grade cutoffs: ``A`` (>= 90), ``B`` (>= 75), ``C`` (>= 60), ``D`` (>= 35),
    and ``F`` (< 35).

    Args:
        average (float): Average mark score.

    Returns:
        str: Single-letter grade (``"A"``, ``"B"``, ``"C"``, ``"D"``, or ``"F"``).

    Example:
        >>> determine_grade(85.0)
        'B'
        >>> determine_grade(34.9)
        'F'
    """
    for minimum, grade in GRADE_THRESHOLDS:
        if average >= minimum:
            return grade
    return "F"


def determine_status(marks: list[int], attendance: int) -> str:
    """Determine whether a student passes or fails the term.

    A student passes only if every subject mark is at least ``35``
    (``MIN_PASS_MARK``) and attendance is at least ``75``
    (``MIN_PASS_ATTENDANCE``).

    Args:
        marks (list[int]): List of subject marks.
        attendance (int): Attendance percentage (0–100).

    Returns:
        str: ``"PASS"`` if all criteria are met, otherwise ``"FAIL"``.

    Example:
        >>> determine_status([35, 35, 35], 75)
        'PASS'
        >>> determine_status([34, 90, 90], 95)
        'FAIL'
    """
    if all(mark >= MIN_PASS_MARK for mark in marks) and attendance >= MIN_PASS_ATTENDANCE:
        return "PASS"
    return "FAIL"


def determine_scholarship(status: str, average: float, attendance: int) -> str:
    """Determine scholarship eligibility for a student.

    A student is eligible only when ``status == "PASS"``,
    ``average >= 85`` (``SCHOLARSHIP_MIN_AVERAGE``), and
    ``attendance >= 90`` (``SCHOLARSHIP_MIN_ATTENDANCE``).

    Args:
        status (str): Term result status (``"PASS"`` or ``"FAIL"``).
        average (float): Student's average score.
        attendance (int): Student's attendance percentage (0–100).

    Returns:
        str: ``"ELIGIBLE"`` if all criteria are satisfied, otherwise
        ``"NOT ELIGIBLE"``.

    Example:
        >>> determine_scholarship("PASS", 85.0, 90)
        'ELIGIBLE'
        >>> determine_scholarship("FAIL", 95.0, 95)
        'NOT ELIGIBLE'
    """
    if (
        status == "PASS"
        and average >= SCHOLARSHIP_MIN_AVERAGE
        and attendance >= SCHOLARSHIP_MIN_ATTENDANCE
    ):
        return "ELIGIBLE"
    return "NOT ELIGIBLE"


def collect_student_record(student_number: int) -> dict:
    """Interactively collect inputs for one student and compute their report.

    Prompts for the student's name, marks for each subject in ``SUBJECTS``
    (``0–100``), and attendance percentage (``0–100``), then computes total,
    average, grade, pass/fail status, and scholarship eligibility.

    Args:
        student_number (int): 1-based student index shown in the section header.

    Returns:
        dict: Dictionary containing keys ``"name"``, ``"marks"``,
        ``"attendance"``, ``"total"``, ``"average"``, ``"grade"``,
        ``"status"``, and ``"scholarship"``.

    Raises:
        EOFError: If standard input reaches end-of-file during input collection.
    """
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
    """Print the formatted term report for a single student.

    Args:
        record (dict): Student record dictionary produced by
            :func:`collect_student_record` containing keys ``"name"``,
            ``"total"``, ``"average"``, ``"grade"``, ``"attendance"``,
            ``"status"``, and ``"scholarship"``.

    Returns:
        None

    Raises:
        KeyError: If any expected key is missing from ``record``.
    """
    print(f"Report for {record['name']}:")
    print(f"  Total: {record['total']}/300")
    print(f"  Average: {record['average']:.2f}")
    print(f"  Grade: {record['grade']}")
    print(f"  Attendance: {record['attendance']}%")
    print(f"  Status: {record['status']}")
    print(f"  Scholarship: {record['scholarship']}")


def summarize_class(records: list[dict]) -> dict:
    """Compute aggregate statistics across all student records.

    Calculates total student count, passed and failed counts, scholarship
    eligible count, overall class average, and the top performer by average.
    Ties keep the first student encountered with that highest average.

    Args:
        records (list[dict]): Non-empty list of student record dictionaries,
            each containing ``"name"``, ``"average"``, ``"status"``, and
            ``"scholarship"``.

    Returns:
        dict: Summary dictionary with keys ``"total_students"``, ``"passed"``,
        ``"failed"``, ``"scholarship_eligible"``, ``"class_average"``,
        ``"top_name"``, and ``"top_average"``.

    Raises:
        ZeroDivisionError: If ``records`` is empty.
        KeyError: If any record is missing a required key.

    Example:
        >>> recs = [
        ...     {"name": "Ananya", "average": 90.0, "status": "PASS", "scholarship": "ELIGIBLE"},
        ...     {"name": "Ravi", "average": 60.0, "status": "FAIL", "scholarship": "NOT ELIGIBLE"},
        ... ]
        >>> summarize_class(recs)["passed"]
        1
    """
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
    """Print the formatted class summary statistics.

    Args:
        summary (dict): Summary dictionary returned by :func:`summarize_class`
            containing keys ``"total_students"``, ``"passed"``, ``"failed"``,
            ``"scholarship_eligible"``, ``"class_average"``, ``"top_name"``,
            and ``"top_average"``.

    Returns:
        None

    Raises:
        KeyError: If any expected key is missing from ``summary``.
    """
    print("\n=== Class Summary ===")
    print(f"Total Students: {summary['total_students']}")
    print(f"Passed: {summary['passed']}")
    print(f"Failed: {summary['failed']}")
    print(f"Scholarship Eligible: {summary['scholarship_eligible']}")
    print(f"Class Average: {summary['class_average']:.2f}")
    print(f"Top Performer: {summary['top_name']} ({summary['top_average']:.2f})")


def main() -> None:
    """Run the interactive Student Term Report System CLI.

    Prompts for the number of students (``1–10``), collects and prints each
    student's report, and prints the overall class summary.

    Returns:
        None

    Raises:
        EOFError: If standard input reaches end-of-file while prompting.
    """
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
