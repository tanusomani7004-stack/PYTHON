
import csv
import os
from datetime import date

STUDENT_FILE = "students.csv"
ATTENDANCE_FILE = "attendance.csv"


def initialize_files():
    if not os.path.exists(STUDENT_FILE):
        with open(STUDENT_FILE, "w", newline="") as file:
            writer = csv.writer(file)
            writer.writerow(["Student_ID", "Name"])

    if not os.path.exists(ATTENDANCE_FILE):
        with open(ATTENDANCE_FILE, "w", newline="") as file:
            writer = csv.writer(file)
            writer.writerow(["Student_ID", "Date", "Status"])


def load_students():
    with open(STUDENT_FILE, "r", newline="") as file:
        return list(csv.DictReader(file))


def add_student():
    students = load_students()

    student_id = input("Enter student ID: ").strip()
    name = input("Enter student name: ").strip()

    if not student_id or not name:
        print("All fields are required!")
        return

    if any(s["Student_ID"] == student_id for s in students):
        print("Student ID already exists!")
        return

    with open(STUDENT_FILE, "a", newline="") as file:
        writer = csv.writer(file)
        writer.writerow([student_id, name])

    print("Student added successfully!")


def view_students():
    students = load_students()

    print("\n========== STUDENT LIST ==========")

    if not students:
        print("No students registered.")
        return

    for student in students:
        print(
            student["Student_ID"],
            "-",
            student["Name"]
        )


def mark_attendance():
    students = load_students()

    if not students:
        print("Please add students first!")
        return

    today = date.today().isoformat()

    with open(ATTENDANCE_FILE, "r", newline="") as file:
        records = list(csv.DictReader(file))

    marked_today = {
        record["Student_ID"]
        for record in records
        if record["Date"] == today
    }

    print("\n========== MARK ATTENDANCE ==========")

    for student in students:
        student_id = student["Student_ID"]

        if student_id in marked_today:
            print(student["Name"], "- Already marked today.")
            continue

        while True:
            status = input(
                f"{student['Name']} (P/A): "
            ).strip().upper()

            if status in ["P", "A"]:
                break

            print("Enter P for Present or A for Absent.")

        with open(ATTENDANCE_FILE, "a", newline="") as file:
            writer = csv.writer(file)
            writer.writerow([
                student_id,
                today,
                "Present" if status == "P" else "Absent"
            ])

    print("Attendance process completed!")


def attendance_report():
    students = load_students()

    with open(ATTENDANCE_FILE, "r", newline="") as file:
        records = list(csv.DictReader(file))

    print("\n========== ATTENDANCE REPORT ==========")

    if not records:
        print("No attendance records available.")
        return

    for student in students:
        student_id = student["Student_ID"]

        student_records = [
            record for record in records
            if record["Student_ID"] == student_id
        ]

        total = len(student_records)

        present = sum(
            1 for record in student_records
            if record["Status"] == "Present"
        )

        absent = total - present

        percentage = (present / total) * 100 if total else 0

        print("\nStudent:", student["Name"])
        print("Total Classes:", total)
        print("Present:", present)
        print("Absent:", absent)
        print("Attendance:", round(percentage, 2), "%")


def low_attendance():
    students = load_students()

    with open(ATTENDANCE_FILE, "r", newline="") as file:
        records = list(csv.DictReader(file))

    print("\n========== LOW ATTENDANCE STUDENTS ==========")

    found = False

    for student in students:
        student_id = student["Student_ID"]

        student_records = [
            record for record in records
            if record["Student_ID"] == student_id
        ]

        if not student_records:
            continue

        present = sum(
            1 for record in student_records
            if record["Status"] == "Present"
        )

        percentage = (present / len(student_records)) * 100

        if percentage < 75:
            found = True
            print(
                student["Name"],
                "-",
                round(percentage, 2),
                "%"
            )

    if not found:
        print("No students below 75% attendance!")


def main():
    initialize_files()

    while True:
        print("\n======= SMART ATTENDANCE MANAGER =======")
        print("1. Add Student")
        print("2. View Students")
        print("3. Mark Attendance")
        print("4. Attendance Report")
        print("5. Low Attendance Students")
        print("6. Exit")

        choice = input("\nEnter your choice: ").strip()

        if choice == "1":
            add_student()

        elif choice == "2":
            view_students()

        elif choice == "3":
            mark_attendance()

        elif choice == "4":
            attendance_report()

        elif choice == "5":
            low_attendance()

        elif choice == "6":
            print("Attendance Manager closed!")
            break

        else:
            print("Invalid choice! Try again.")


if __name__ == "__main__":
    main()
