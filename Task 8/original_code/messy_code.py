"""Monolithic student term performance and scholarship calculator (messy baseline)."""


def main():
    print("=== Student Term Report System ===")
    while True:
        try:
            n = int(input("Enter number of students (1-10): "))
            if n >= 1 and n <= 10:
                break
            else:
                print("Please enter a number between 1 and 10.")
        except ValueError:
            print("Invalid input. Enter a whole number.")

    recs = []
    p_cnt = 0
    f_cnt = 0
    s_cnt = 0
    all_avg = 0.0
    best_nm = ""
    best_av = -1.0

    idx = 1
    while idx <= n:
        print(f"\n--- Student {idx} ---")
        while True:
            nm = input("Enter student name: ").strip()
            if nm != "":
                break
            print("Name cannot be empty.")

        while True:
            try:
                m1 = int(input("Enter Math marks (0-100): "))
                if m1 >= 0 and m1 <= 100:
                    break
                else:
                    print("Marks must be between 0 and 100.")
            except ValueError:
                print("Invalid input. Enter a whole number.")

        while True:
            try:
                m2 = int(input("Enter Science marks (0-100): "))
                if m2 >= 0 and m2 <= 100:
                    break
                else:
                    print("Marks must be between 0 and 100.")
            except ValueError:
                print("Invalid input. Enter a whole number.")

        while True:
            try:
                m3 = int(input("Enter English marks (0-100): "))
                if m3 >= 0 and m3 <= 100:
                    break
                else:
                    print("Marks must be between 0 and 100.")
            except ValueError:
                print("Invalid input. Enter a whole number.")

        while True:
            try:
                att = int(input("Enter attendance percentage (0-100): "))
                if att >= 0 and att <= 100:
                    break
                else:
                    print("Attendance must be between 0 and 100.")
            except ValueError:
                print("Invalid input. Enter a whole number.")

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

        idx = idx + 1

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
