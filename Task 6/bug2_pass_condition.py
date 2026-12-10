marks = [80, 30, 90]

if marks and all(mark >= 35 for mark in marks):
    print("PASS")
else:
    print("FAIL")
