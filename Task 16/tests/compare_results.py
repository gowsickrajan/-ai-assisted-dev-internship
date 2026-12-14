"""Automated comparison test runner for Python and JavaScript Student Marks Calculators."""

from dataclasses import dataclass
from pathlib import Path
import subprocess
import sys

TASK_DIR = Path(__file__).resolve().parent.parent
PYTHON_SCRIPT = TASK_DIR / "python" / "student_marks.py"
JS_SCRIPT = TASK_DIR / "javascript" / "student_marks.js"


@dataclass
class ComparisonCase:
    """One test scenario executed identically on Python and JavaScript."""

    case_id: int
    name: str
    stdin_data: str
    expected_exit_code: int
    expected_snippets: list[str]


TEST_CASES: list[ComparisonCase] = [
    ComparisonCase(
        1,
        "Passing marks (80, 75, 90)",
        "Arun\n80\n75\n90\n",
        0,
        ["Student: Arun", "Marks: 80.00, 75.00, 90.00", "Total: 245.00", "Average: 81.67", "Result: PASS"],
    ),
    ComparisonCase(
        2,
        "Failing marks (30, 70, 80)",
        "Ravi\n30\n70\n80\n",
        0,
        ["Student: Ravi", "Marks: 30.00, 70.00, 80.00", "Total: 180.00", "Average: 60.00", "Result: FAIL"],
    ),
    ComparisonCase(
        3,
        "Minimum passing marks (35, 35, 35)",
        "Meena\n35\n35\n35\n",
        0,
        ["Student: Meena", "Marks: 35.00, 35.00, 35.00", "Total: 105.00", "Average: 35.00", "Result: PASS"],
    ),
    ComparisonCase(
        4,
        "Zero marks (0, 0, 0)",
        "Karthik\n0\n0\n0\n",
        0,
        ["Student: Karthik", "Marks: 0.00, 0.00, 0.00", "Total: 0.00", "Average: 0.00", "Result: FAIL"],
    ),
    ComparisonCase(
        5,
        "Maximum marks (100, 100, 100)",
        "Divya\n100\n100\n100\n",
        0,
        ["Student: Divya", "Marks: 100.00, 100.00, 100.00", "Total: 300.00", "Average: 100.00", "Result: PASS"],
    ),
    ComparisonCase(
        6,
        "Negative mark (-1, 50, 60)",
        "Arun\n-1\n50\n60\n",
        1,
        ["Error: Marks for Subject 1 must be between 0 and 100."],
    ),
    ComparisonCase(
        7,
        "Above maximum (101, 50, 60)",
        "Arun\n101\n50\n60\n",
        1,
        ["Error: Marks for Subject 1 must be between 0 and 100."],
    ),
    ComparisonCase(
        8,
        "Decimal marks (75.5, 80.5, 90.5)",
        "Ananya\n75.5\n80.5\n90.5\n",
        0,
        ["Student: Ananya", "Marks: 75.50, 80.50, 90.50", "Total: 246.50", "Average: 82.17", "Result: PASS"],
    ),
    ComparisonCase(
        9,
        "Invalid text input ('abc')",
        "Arun\nabc\n50\n60\n",
        1,
        ["Error: Invalid text input for Subject 1. Please enter a valid number."],
    ),
    ComparisonCase(
        10,
        "Missing input (EOF before Subject 2)",
        "Arun\n80\n",
        1,
        ["Error: Missing input for Subject 2."],
    ),
    ComparisonCase(
        11,
        "Blank mark input ('')",
        "Arun\n\n50\n60\n",
        1,
        ["Error: Missing input for Subject 1. Please enter a mark between 0 and 100."],
    ),
    ComparisonCase(
        12,
        "Empty student name ('   ')",
        "   \n80\n75\n90\n",
        1,
        ["Error: Student name cannot be empty."],
    ),
    ComparisonCase(
        13,
        "Decimal just below pass mark (34.99, 90, 95)",
        "Deepa\n34.99\n90\n95\n",
        0,
        ["Student: Deepa", "Marks: 34.99, 90.00, 95.00", "Total: 219.99", "Average: 73.33", "Result: FAIL"],
    ),
    ComparisonCase(
        14,
        "Mixed alphanumeric text ('80abc')",
        "Arun\n80abc\n50\n60\n",
        1,
        ["Error: Invalid text input for Subject 1. Please enter a valid number."],
    ),
]


def run_program(command: list[str], stdin_data: str) -> tuple[int, str, str]:
    """Execute a CLI script with provided stdin and normalize line endings."""
    result = subprocess.run(
        command,
        input=stdin_data,
        text=True,
        capture_output=True,
        timeout=10,
        check=False,
    )
    stdout = result.stdout.replace("\r\n", "\n")
    stderr = result.stderr.replace("\r\n", "\n")
    return result.returncode, stdout, stderr


def main() -> int:
    """Run all test cases on both Python and JavaScript and compare results."""
    passed = 0
    failed = 0

    print("=== Python vs JavaScript Comparison Test Suite ===")
    print(f"Python script: {PYTHON_SCRIPT}")
    print(f"JavaScript script: {JS_SCRIPT}\n")

    for case in TEST_CASES:
        py_code, py_out, py_err = run_program([sys.executable, "-B", str(PYTHON_SCRIPT)], case.stdin_data)
        js_code, js_out, js_err = run_program(["node", str(JS_SCRIPT)], case.stdin_data)

        errors: list[str] = []
        if py_code != case.expected_exit_code:
            errors.append(f"Python exit code {py_code} != expected {case.expected_exit_code}")
        if js_code != case.expected_exit_code:
            errors.append(f"JavaScript exit code {js_code} != expected {case.expected_exit_code}")
        if py_err or js_err:
            errors.append(f"Unexpected stderr (py={py_err!r}, js={js_err!r})")
        for snippet in case.expected_snippets:
            if snippet not in py_out:
                errors.append(f"Python stdout missing {snippet!r}")
            if snippet not in js_out:
                errors.append(f"JavaScript stdout missing {snippet!r}")
        if py_out != js_out:
            errors.append(f"Stdout mismatch!\n  PY: {py_out!r}\n  JS: {js_out!r}")

        if errors:
            failed += 1
            print(f"[FAIL] Test {case.case_id:02d}: {case.name}")
            for err in errors:
                print(f"       - {err}")
        else:
            passed += 1
            last_line = py_out.strip().splitlines()[-1] if py_out.strip() else ""
            print(f"[PASS] Test {case.case_id:02d}: {case.name} -> exit={py_code}, identical output | {last_line}")

    print("\n=== Summary ===")
    print(f"Total executed : {len(TEST_CASES)}")
    print(f"Passed         : {passed}")
    print(f"Failed         : {failed}")
    return 0 if failed == 0 else 1


if __name__ == "__main__":
    sys.exit(main())
