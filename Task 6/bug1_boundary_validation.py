"""A simple calculator for a student's marks in three subjects."""


# Ask for one mark again until the user enters a whole number from 0 to 100.
def get_mark(subject_name):
    while True:
        try:
            mark = int(input(f"Enter marks for {subject_name} (0-100): "))
        except ValueError:
            print("Please enter a whole number.")
            continue

        if 0 <= mark <= 100:
            return mark

        print("Marks must be between 0 and 100. Please try again.")


# Step 1: Get the student's name.
student_name = input("Enter the student's name: ")

# Step 2: Get marks for the three subjects.
subject_1 = get_mark("Subject 1")
subject_2 = get_mark("Subject 2")
subject_3 = get_mark("Subject 3")

# Step 3: Calculate the total and average marks.
total_marks = subject_1 + subject_2 + subject_3
average_marks = total_marks / 3

# Step 4: A student passes only if every subject mark is at least 35.
if subject_1 >= 35 and subject_2 >= 35 and subject_3 >= 35:
    result = "PASS"
else:
    result = "FAIL"

# Step 5: Display the results.
print("\n--- Student Marks ---")
print(f"Student: {student_name}")
print(f"Total marks: {total_marks}")
print(f"Average marks: {average_marks:.2f}")
print(f"Result: {result}")
