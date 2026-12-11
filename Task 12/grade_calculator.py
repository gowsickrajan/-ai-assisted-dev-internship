"""Simple Student Grade Calculator for Task 12."""


def get_student_name() -> str:
    """Prompt until a non-empty student name is entered."""
    while True:
        name = input("Enter the student's name: ").strip()
        if name:
            return name
        print("Student name cannot be empty.")


def get_mark(subject_name: str) -> int:
    """Prompt until a whole-number mark from 0 to 100 inclusive is entered."""
    while True:
        try:
            mark = int(input(f"Enter marks for {subject_name} (0-100): "))
        except ValueError:
            print("Please enter a whole number.")
            continue

        if 0 <= mark <= 100:
            return mark

        print("Marks must be between 0 and 100. Please try again.")


def calculate_total_and_average(marks: list[int]) -> tuple[int, float]:
    """Return the total marks and average across the given subject marks."""
    total = sum(marks)
    average = total / len(marks)
    return total, average


def determine_result(marks: list[int]) -> str:
    """Return PASS only when every mark is at least 35; otherwise return FAIL."""
    if all(mark >= 35 for mark in marks):
        return "PASS"
    return "FAIL"


def main() -> None:
    """Collect student details, compute grade summary, and display the result."""
    name = get_student_name()
    marks = [
        get_mark("Subject 1"),
        get_mark("Subject 2"),
        get_mark("Subject 3"),
    ]

    total, average = calculate_total_and_average(marks)
    result = determine_result(marks)

    print("\n--- Student Grade Report ---")
    print(f"Student: {name}")
    print(f"Marks: {marks[0]}, {marks[1]}, {marks[2]}")
    print(f"Total: {total}/300")
    print(f"Average: {average:.2f}")
    print(f"Result: {result}")


if __name__ == "__main__":
    main()
