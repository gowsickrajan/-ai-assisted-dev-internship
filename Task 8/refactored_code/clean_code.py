"""Refactored student term performance and scholarship calculator."""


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


def main():
    print("=== Student Term Report System ===")
    student_count = get_valid_int(
        "Enter number of students (1-10): ",
        1,
        10,
        "Please enter a number between 1 and 10.",
    )

    recs = []
    p_cnt = 0
    f_cnt = 0
    s_cnt = 0
    all_avg = 0.0
    best_nm = ""
    best_av = -1.0

    for idx in range(1, student_count + 1):
        print(f"\n--- Student {idx} ---")
        nm = get_non_empty_text("Enter student name: ", "Name cannot be empty.")
        m1 = get_valid_int("Enter Math marks (0-100): ", 0, 100, "Marks must be between 0 and 100.")
        m2 = get_valid_int("Enter Science marks (0-100): ", 0, 100, "Marks must be between 0 and 100.")
        m3 = get_valid_int("Enter English marks (0-100): ", 0, 100, "Marks must be between 0 and 100.")
        att = get_valid_int(
            "Enter attendance percentage (0-100): ",
            0,
            100,
            "Attendance must be between 0 and 100.",
        )

        tot = m1 + m2 + m3
        av = tot / 3

        if av >= 90:
            gr = "A"
        elif av >= 75:
            gr = "B"
        elif av >= 60:
            gr = "C"
        elif av >= 35:
            gr = "D"
        else:
            gr = "F"

        if m1 >= 35 and m2 >= 35 and m3 >= 35 and att >= 75:
            st = "PASS"
            p_cnt = p_cnt + 1
        else:
            st = "FAIL"
            f_cnt = f_cnt + 1

        if st == "PASS" and av >= 85 and att >= 90:
            sch = "ELIGIBLE"
            s_cnt = s_cnt + 1
        else:
            sch = "NOT ELIGIBLE"

        all_avg = all_avg + av
        if av > best_av:
            best_av = av
            best_nm = nm

        recs.append({
            "name": nm,
            "m1": m1,
            "m2": m2,
            "m3": m3,
            "att": att,
            "tot": tot,
            "av": av,
            "gr": gr,
            "st": st,
            "sch": sch,
        })

        print(f"Report for {nm}:")
        print(f"  Total: {tot}/300")
        print(f"  Average: {av:.2f}")
        print(f"  Grade: {gr}")
        print(f"  Attendance: {att}%")
        print(f"  Status: {st}")
        print(f"  Scholarship: {sch}")

    cls_av = all_avg / len(recs)
    print("\n=== Class Summary ===")
    print(f"Total Students: {len(recs)}")
    print(f"Passed: {p_cnt}")
    print(f"Failed: {f_cnt}")
    print(f"Scholarship Eligible: {s_cnt}")
    print(f"Class Average: {cls_av:.2f}")
    print(f"Top Performer: {best_nm} ({best_av:.2f})")


if __name__ == "__main__":
    main()
