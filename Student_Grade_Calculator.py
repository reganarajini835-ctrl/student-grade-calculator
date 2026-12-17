
# ============================================================
#              STUDENT GRADE CALCULATOR
# ============================================================

# Tuple: Stores fixed subject names
SUBJECTS = ("Python", "Mathematics", "English", "Physics", "Data Analytics")

# Dictionary: Stores all student records
students = {}


# ------------------------------------------------------------
# FUNCTION 1: Calculate grade based on average marks
# ------------------------------------------------------------
def calculate_grade(average):

    if average >= 90:
        return "A+"
    elif average >= 80:
        return "A"
    elif average >= 70:
        return "B"
    elif average >= 60:
        return "C"
    elif average >= 50:
        return "D"
    else:
        return "F"


# ------------------------------------------------------------
# FUNCTION 2: Calculate student results
# ------------------------------------------------------------
def calculate_result(marks):

    total = sum(marks)
    average = total / len(marks)

    highest = max(marks)
    lowest = min(marks)

    grade = calculate_grade(average)

    if lowest >= 40:
        status = "PASS"
    else:
        status = "FAIL"

    return total, average, highest, lowest, grade, status


# ------------------------------------------------------------
# FUNCTION 3: Add a new student
# ------------------------------------------------------------
def add_student():

    roll_no = input("\nEnter Student Roll Number: ").strip()

    if roll_no in students:
        print("Student already exists!")
        return

    name = input("Enter Student Name: ").strip()

    if name == "":
        print("Name cannot be empty!")
        return

    marks = []

    print("\nEnter marks for each subject (0-100):")

    # For loop: Collect marks subject by subject
    for subject in SUBJECTS:

        while True:

            try:
                mark = float(input(f"Enter {subject} marks: "))

                if 0 <= mark <= 100:
                    marks.append(mark)
                    break
                else:
                    print("Marks must be between 0 and 100.")

            except ValueError:
                print("Please enter a valid number.")

    # Dictionary: Store student information
    students[roll_no] = {
        "name": name,
        "marks": marks
    }

    print("\nStudent added successfully!")


# ------------------------------------------------------------
# FUNCTION 4: Display individual student result
# ------------------------------------------------------------
def display_student():

    roll_no = input("\nEnter Roll Number: ").strip()

    if roll_no not in students:
        print("Student not found!")
        return

    student = students[roll_no]

    name = student["name"]
    marks = student["marks"]

    total, average, highest, lowest, grade, status = calculate_result(marks)

    print("\n========== STUDENT RESULT ==========")

    print("Roll Number :", roll_no)
    print("Name        :", name)

    print("\nSubject-wise Marks:")

    # Loop through tuple and list together
    for i in range(len(SUBJECTS)):
        print(f"{SUBJECTS[i]:20} : {marks[i]}")

    print("------------------------------------")
    print("Total Marks :", total, "/", len(SUBJECTS) * 100)
    print("Average     :", round(average, 2))
    print("Highest     :", highest)
    print("Lowest      :", lowest)
    print("Grade       :", grade)
    print("Result      :", status)
    print("====================================")


# ------------------------------------------------------------
# FUNCTION 5: Display all students
# ------------------------------------------------------------
def display_all_students():

    if len(students) == 0:
        print("\nNo student records available!")
        return

    print("\n================ ALL STUDENTS ================")

    print(f"{'Roll No':12}{'Name':20}{'Average':12}{'Grade':10}{'Status'}")

    print("-" * 65)

    # Dictionary loop
    for roll_no, student in students.items():

        marks = student["marks"]

        total, average, highest, lowest, grade, status = calculate_result(marks)

        print(f"{roll_no:12}{student['name']:20}{average:<12.2f}{grade:10}{status}")

    print("=" * 65)


# ------------------------------------------------------------
# FUNCTION 6: Class performance analysis
# ------------------------------------------------------------
def class_analysis():

    if len(students) == 0:
        print("\nNo student records available!")
        return

    averages = []

    # Collect every student's average
    for student in students.values():

        result = calculate_result(student["marks"])
        averages.append(result[1])

    class_average = sum(averages) / len(averages)

    highest_average = max(averages)
    lowest_average = min(averages)

    passed = 0
    failed = 0

    # Count pass and fail students
    for average in averages:

        if average >= 40:
            passed += 1
        else:
            failed += 1

    total_students = len(students)

    pass_percentage = (passed / total_students) * 100

    print("\n========== CLASS PERFORMANCE ==========")

    print("Total Students :", total_students)
    print("Class Average  :", round(class_average, 2))
    print("Highest Average:", highest_average)
    print("Lowest Average :", lowest_average)
    print("Passed         :", passed)
    print("Failed         :", failed)
    print("Pass Percentage:", round(pass_percentage, 2), "%")

    print("=======================================")


# ------------------------------------------------------------
# FUNCTION 7: Find the class topper
# ------------------------------------------------------------
def find_topper():

    if len(students) == 0:
        print("\nNo student records available!")
        return

    topper_roll = ""
    topper_average = -1

    for roll_no, student in students.items():

        result = calculate_result(student["marks"])
        average = result[1]

        if average > topper_average:
            topper_average = average
            topper_roll = roll_no

    topper = students[topper_roll]

    print("\n========== CLASS TOPPER ==========")
    print("Roll Number :", topper_roll)
    print("Name        :", topper["name"])
    print("Average     :", round(topper_average, 2))
    print("Grade       :", calculate_grade(topper_average))
    print("==================================")


# ------------------------------------------------------------
# FUNCTION 8: Delete a student record
# ------------------------------------------------------------
def delete_student():

    roll_no = input("\nEnter Roll Number to delete: ").strip()

    if roll_no in students:

        del students[roll_no]

        print("Student record deleted successfully!")

    else:
        print("Student not found!")


# ------------------------------------------------------------
# MAIN PROGRAM: Menu-driven application
# ------------------------------------------------------------

def main():

    while True:

        print("\n")
        print("========================================")
        print("       STUDENT GRADE CALCULATOR")
        print("========================================")

        print("1. Add Student")
        print("2. Display Student Result")
        print("3. Display All Students")
        print("4. Class Performance Analysis")
        print("5. Find Class Topper")
        print("6. Delete Student")
        print("7. Exit")

        print("========================================")

        choice = input("Enter your choice (1-7): ")

        if choice == "1":

            add_student()

        elif choice == "2":

            display_student()

        elif choice == "3":

            display_all_students()

        elif choice == "4":

            class_analysis()

        elif choice == "5":

            find_topper()

        elif choice == "6":

            delete_student()

        elif choice == "7":

            print("\nThank you for using Student Grade Calculator!")
            break

        else:

            print("\nInvalid choice! Please select between 1 and 7.")


SUBJECTS = ("Python", "Mathematics", "English", "Physics", "Data Analytics")
PASS_MARK = 40
students = {}  # roll number -> student dictionary


# -------------------- INPUT VALIDATION --------------------

def get_non_empty(prompt):
    while True:
        value = input(prompt).strip()
        if value:
            return value
        print("This field cannot be empty. Please try again.")


def get_name(prompt="Enter student name: "):
    while True:
        name = input(prompt).strip()
        if name and not name.isdigit():
            return name
        print("Name cannot be empty or contain only numbers.")


def get_roll(prompt="Enter roll number: "):
    while True:
        roll = input(prompt).strip()
        if roll:
            return roll
        print("Roll number cannot be empty.")


def get_number(prompt, minimum, maximum):
    while True:
        try:
            value = float(input(prompt))
            if minimum <= value <= maximum:
                return value
            print(f"Enter a value between {minimum} and {maximum}.")
        except ValueError:
            print("Invalid input. Please enter a numeric value.")


def format_number(value):
    return f"{value:.2f}".rstrip("0").rstrip(".")


# -------------------- CALCULATIONS --------------------

def calculate_total(student):
    return sum(student["marks"])


def calculate_average(student):
    return calculate_total(student) / len(SUBJECTS)


def calculate_grade(average):
    if average >= 90:
        return "A+"
    elif average >= 80:
        return "A"
    elif average >= 70:
        return "B"
    elif average >= 60:
        return "C"
    elif average >= 50:
        return "D"
    else:
        return "F"


def calculate_result(student):
    if all(mark >= PASS_MARK for mark in student["marks"]):
        return "PASS"
    return "FAIL"


def failed_subject_indexes(student):
    return [i for i, mark in enumerate(student["marks"]) if mark < PASS_MARK]


def find_student(roll):
    student = students.get(roll)
    if student is None:
        print("Student not found.")
    return student


# -------------------- FEATURE 1: ADD STUDENT --------------------

def add_student():
    print("\n========== ADD STUDENT ==========")
    roll = get_roll("Enter roll number: ")

    if roll in students:
        print("Duplicate roll number. Student was not added.")
        return

    name = get_name()
    marks = []

    for subject in SUBJECTS:
        marks.append(get_number(f"Enter {subject} marks (0-100): ", 0, 100))

    attendance = get_number("Enter attendance percentage (0-100): ", 0, 100)

    students[roll] = {
        "name": name,
        "marks": marks,
        "attendance": attendance
    }
    print("Student added successfully!")


# -------------------- FEATURE 2: INDIVIDUAL RESULT --------------------

def display_student_result(roll=None):
    if roll is None:
        roll = get_roll("Enter roll number: ")

    student = find_student(roll)
    if student is None:
        return

    total = calculate_total(student)
    average = calculate_average(student)
    highest = max(student["marks"])
    lowest = min(student["marks"])
    grade = calculate_grade(average)
    result = calculate_result(student)
    attendance_eligible = student["attendance"] >= 75

    print("\n========== STUDENT RESULT ==========")
    print(f"Roll Number : {roll}")
    print(f"Name        : {student['name']}")
    print("\nSubject-wise Marks:")
    for subject, mark in zip(SUBJECTS, student["marks"]):
        print(f"{subject:<18}: {format_number(mark)}")

    print("------------------------------------")
    print(f"Total Marks : {format_number(total)} / 500")
    print(f"Average     : {average:.2f}")
    print(f"Highest     : {format_number(highest)}")
    print(f"Lowest      : {format_number(lowest)}")
    print(f"Grade       : {grade}")
    print(f"Academic Result       : {result}")
    print(f"Attendance            : {format_number(student['attendance'])}%")
    print("Examination Eligibility: " +
          ("ELIGIBLE" if attendance_eligible else "NOT ELIGIBLE"))
    if not attendance_eligible:
        print("Reason: Attendance below 75%.")
    print("====================================")


# -------------------- FEATURE 3: DISPLAY ALL STUDENTS --------------------

def display_all_students():
    print("\n========== ALL STUDENTS ==========")
    if not students:
        print("No student records available.")
        return

    print(f"{'Roll No':<12}{'Name':<20}{'Average':<12}{'Grade':<8}{'Result':<8}")
    print("-" * 60)
    for roll, student in students.items():
        average = calculate_average(student)
        print(f"{roll:<12}{student['name']:<20}{average:<12.2f}"
              f"{calculate_grade(average):<8}{calculate_result(student):<8}")


# -------------------- FEATURE 4: CLASS PERFORMANCE --------------------

def class_performance():
    print("\n========== CLASS PERFORMANCE ANALYSIS ==========")
    if not students:
        print("No student records available.")
        return

    averages = [calculate_average(s) for s in students.values()]
    passed = sum(1 for s in students.values() if calculate_result(s) == "PASS")
    failed = len(students) - passed
    class_average = sum(averages) / len(averages)
    pass_percentage = (passed / len(students)) * 100

    print("Total Students       :", len(students))
    print(f"Overall Class Average: {class_average:.2f}")
    print(f"Highest Student Average: {max(averages):.2f}")
    print(f"Lowest Student Average : {min(averages):.2f}")
    print("Passed Students      :", passed)
    print("Failed Students      :", failed)
    print(f"Class Pass Percentage: {pass_percentage:.2f}%")


# -------------------- FEATURE 5: CLASS TOPPER --------------------

def find_class_topper():
    print("\n========== CLASS TOPPER ==========")
    if not students:
        print("No student records available.")
        return

    roll, student = max(students.items(),
                        key=lambda item: calculate_average(item[1]))
    average = calculate_average(student)
    print("Roll Number:", roll)
    print("Name       :", student["name"])
    print(f"Average    : {average:.2f}")
    print("Grade      :", calculate_grade(average))


# -------------------- FEATURE 6: DELETE STUDENT --------------------

def delete_student():
    print("\n========== DELETE STUDENT ==========")
    roll = get_roll("Enter roll number to delete: ")
    if roll in students:
        deleted_name = students[roll]["name"]
        del students[roll]
        print(f"Record for {deleted_name} deleted successfully.")
    else:
        print("Student not found.")


# -------------------- FEATURE 7: UPDATE ANY STUDENT MARKS --------------------

def update_student_marks():
    print("\n========== UPDATE STUDENT MARKS ==========")
    roll = get_roll("Enter roll number: ")
    student = find_student(roll)
    if student is None:
        return

    print("Subjects:")
    for index, subject in enumerate(SUBJECTS, start=1):
        print(f"{index}. {subject}")

    choice = get_number("Choose subject number (1-5): ", 1, 5)
    index = int(choice) - 1
    new_mark = get_number(f"Enter new {SUBJECTS[index]} marks (0-100): ", 0, 100)
    student["marks"][index] = new_mark
    print("Marks updated successfully.")
    display_student_result(roll)


# -------------------- CHALLENGE 1: SUBJECT-WISE ANALYSIS --------------------

def subject_wise_analysis():
    print("\n========== SUBJECT ANALYSIS ==========")
    if not students:
        print("No student records available.")
        return

    for index, subject in enumerate(SUBJECTS):
        subject_marks = [s["marks"][index] for s in students.values()]
        highest = max(subject_marks)
        lowest = min(subject_marks)
        average = sum(subject_marks) / len(subject_marks)
        topper_names = [
            s["name"] for s in students.values()
            if s["marks"][index] == highest
        ]
        passed = sum(1 for mark in subject_marks if mark >= PASS_MARK)
        failed = len(subject_marks) - passed

        print(f"\nSubject: {subject}")
        print(f"Class Average       : {average:.2f}")
        print(f"Highest Marks       : {format_number(highest)}")
        print(f"Lowest Marks        : {format_number(lowest)}")
        print("Topper               :", ", ".join(topper_names))
        print("Students Passed      :", passed)
        print("Students Failed      :", failed)
        print("-" * 38)


# -------------------- CHALLENGE 2: STUDENT RANKING --------------------

def student_ranking():
    print("\n========== STUDENT RANKING ==========")
    if not students:
        print("No student records available.")
        return

    ordered = sorted(
        students.items(),
        key=lambda item: calculate_average(item[1]),
        reverse=True
    )

    print(f"{'Rank':<7}{'Roll No':<12}{'Name':<20}{'Average':<12}{'Grade':<8}")
    previous_average = None
    current_rank = 0

    for position, (roll, student) in enumerate(ordered, start=1):
        average = calculate_average(student)
        if previous_average is None or average != previous_average:
            current_rank = position
        print(f"{current_rank:<7}{roll:<12}{student['name']:<20}"
              f"{average:<12.2f}{calculate_grade(average):<8}")
        previous_average = average


# -------------------- CHALLENGE 3: SCHOLARSHIP --------------------

def scholarship_eligibility():
    print("\n======= SCHOLARSHIP ELIGIBILITY =======")
    eligible_count = 0

    for roll, student in students.items():
        average = calculate_average(student)
        python_marks = student["marks"][0]
        maths_marks = student["marks"][1]

        if (average >= 85 and python_marks >= 80 and maths_marks >= 80
                and calculate_result(student) == "PASS"):
            eligible_count += 1
            print(f"\nRoll No: {roll}")
            print("Name   :", student["name"])
            print(f"Average: {average:.2f}")
            print("Status : Eligible")

    if eligible_count == 0:
        print("No students are eligible for the scholarship.")
    else:
        print("\nTotal Eligible Students:", eligible_count)
    print("=======================================")


# -------------------- CHALLENGE 4: RE-EXAMINATION --------------------

def re_examination_management():
    print("\n======= RE-EXAMINATION LIST =======")
    failed_records = []

    for roll, student in students.items():
        failed_indexes = failed_subject_indexes(student)
        if failed_indexes:
            failed_records.append((roll, student, failed_indexes))
            print(f"\nRoll No: {roll}")
            print("Name:", student["name"])
            for index in failed_indexes:
                print(f"Failed Subject: {SUBJECTS[index]}")
                print(f"Previous Marks: {format_number(student['marks'][index])}")

    if not failed_records:
        print("No students have failed any subjects.")
        return

    roll = get_roll("\nEnter student roll number for re-examination: ")
    student = students.get(roll)

    if student is None:
        print("Student not found.")
        return

    failed_indexes = failed_subject_indexes(student)
    if not failed_indexes:
        print("This student has no failed subjects. No marks can be updated.")
        return

    for index in failed_indexes:
        subject = SUBJECTS[index]
        new_mark = get_number(f"Enter new {subject} marks (0-100): ", 0, 100)
        student["marks"][index] = new_mark

    print("\nMarks updated successfully!")
    display_student_result(roll)


# -------------------- CHALLENGE 5: COMPARE TWO STUDENTS --------------------

def compare_two_students():
    print("\n======= STUDENT COMPARISON =======")
    roll1 = get_roll("Enter first student roll number: ")
    roll2 = get_roll("Enter second student roll number: ")

    student1 = students.get(roll1)
    student2 = students.get(roll2)

    if student1 is None or student2 is None:
        print("One or both students were not found.")
        return
    if roll1 == roll2:
        print("Please enter two different roll numbers.")
        return

    print(f"\nStudent 1: {student1['name']}")
    print(f"Student 2: {student2['name']}")
    print(f"\n{'Subject':<20}{student1['name']:<12}{student2['name']:<12}Better Performer")

    for index, subject in enumerate(SUBJECTS):
        mark1 = student1["marks"][index]
        mark2 = student2["marks"][index]
        if mark1 > mark2:
            better = student1["name"]
        elif mark2 > mark1:
            better = student2["name"]
        else:
            better = "Tie"
        print(f"{subject:<20}{mark1:<12.1f}{mark2:<12.1f}{better}")

    average1 = calculate_average(student1)
    average2 = calculate_average(student2)
    print("\n" + "-" * 45)
    print(f"{student1['name']} Average: {average1:.2f}")
    print(f"{student2['name']} Average: {average2:.2f}")

    if average1 > average2:
        print("Overall Better Performer:", student1["name"])
    elif average2 > average1:
        print("Overall Better Performer:", student2["name"])
    else:
        print("Overall Result: Both students have equal averages.")
    print("==================================")


# -------------------- CHALLENGE 6: ATTENDANCE MANAGEMENT --------------------

def attendance_management():
    print("\n======= ATTENDANCE MANAGEMENT =======")
    if not students:
        print("No student records available.")
        return

    print("\nStudents below 75% attendance:")
    found = False
    for roll, student in students.items():
        if student["attendance"] < 75:
            found = True
            print(f"Roll No: {roll} | Name: {student['name']} | "
                  f"Attendance: {student['attendance']:.2f}% | NOT ELIGIBLE")

    if not found:
        print("All students have at least 75% attendance.")

    update = input("\nDo you want to update a student's attendance? (yes/no): ").strip().lower()
    if update == "yes":
        roll = get_roll("Enter roll number: ")
        student = find_student(roll)
        if student is not None:
            student["attendance"] = get_number(
                "Enter new attendance percentage (0-100): ", 0, 100
            )
            print("Attendance updated successfully.")


# -------------------- CHALLENGE 8: EXPORT CSV --------------------

def export_results_to_csv():
    print("\n========== EXPORT STUDENT REPORT ==========")
    if not students:
        print("No student records to export.")
        return

    filename = "student_results.csv"
    headers = [
        "Roll Number", "Student Name", "Python Marks", "Mathematics Marks",
        "English Marks", "Physics Marks", "Data Analytics Marks",
        "Total Marks", "Average", "Grade", "Result", "Attendance"
    ]

    with open(filename, "w", newline="", encoding="utf-8") as file:
        writer = csv.writer(file)
        writer.writerow(headers)

        for roll, student in students.items():
            total = calculate_total(student)
            average = calculate_average(student)
            writer.writerow([
                roll, student["name"], *student["marks"],
                total, round(average, 2), calculate_grade(average),
                calculate_result(student), student["attendance"]
            ])

    print(f"Export successful: {filename}")

    # In Google Colab, show a download link automatically.
    try:
        from google.colab import files
        files.download(filename)
    except ImportError:
        print("File saved in the current folder.")


# -------------------- MAIN MENU --------------------

def display_menu():
    print("\n" + "=" * 45)
    print("       ADVANCED STUDENT MANAGEMENT")
    print("=" * 45)
    print("1.  Add Student")
    print("2.  Display Student Result")
    print("3.  Display All Students")
    print("4.  Class Performance Analysis")
    print("5.  Find Class Topper")
    print("6.  Delete Student")
    print("7.  Update Student Marks")
    print("8.  Student Ranking")
    print("9.  Subject-Wise Analysis")
    print("10. Scholarship Eligibility")
    print("11. Re-Examination Management")
    print("12. Compare Two Students")
    print("13. Attendance Management")
    print("14. Export Results to CSV")
    print("15. Exit")
    print("=" * 45)


def main():
    while True:
        display_menu()
        choice = input("Enter your choice: ").strip()

        if choice == "1":
            add_student()
        elif choice == "2":
            display_student_result()
        elif choice == "3":
            display_all_students()
        elif choice == "4":
            class_performance()
        elif choice == "5":
            find_class_topper()
        elif choice == "6":
            delete_student()
        elif choice == "7":
            update_student_marks()
        elif choice == "8":
            student_ranking()
        elif choice == "9":
            subject_wise_analysis()
        elif choice == "10":
            scholarship_eligibility()
        elif choice == "11":
            re_examination_management()
        elif choice == "12":
            compare_two_students()
        elif choice == "13":
            attendance_management()
        elif choice == "14":
            export_results_to_csv()
        elif choice == "15":
            print("Thank you for using Student Grade Calculator. Goodbye!")
            break
        else:
            print("Invalid menu option. Please enter a number from 1 to 15.")


# Start the application
main()