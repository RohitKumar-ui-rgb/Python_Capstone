
"""
Student Management System - Core Logic & CLI Module

Handles loading/saving student records in JSON, grade and percentage
calculations, validation, search, deletion, and class performance summary.
Can be imported by main.py (GUI) or run directly for the command-line version.
"""

import json
import os

# Store students.json in the same folder as this script
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
FILE_NAME = os.path.join(BASE_DIR, "students.json")

SUBJECTS = [
    "English",
    "Mathematics",
    "Physics",
    "Chemistry",
    "Computer Science"
]

PASS_MARK = 33  # Minimum marks required in each subject to pass


def load_students(file_path=FILE_NAME):
    """Load student records from the JSON file."""
    if os.path.exists(file_path):
        try:
            with open(file_path, "r", encoding="utf-8") as file:
                data = json.load(file)
                return data if isinstance(data, list) else []
        except (json.JSONDecodeError, OSError):
            return []
    return []


def save_students(students, file_path=FILE_NAME):
    """Save all student records to the JSON file."""
    with open(file_path, "w", encoding="utf-8") as file:
        json.dump(students, file, indent=4)


def calculate_grade(percentage):
    """Return letter grade based on percentage."""
    if percentage >= 90:
        return "A+"
    elif percentage >= 80:
        return "A"
    elif percentage >= 70:
        return "B"
    elif percentage >= 60:
        return "C"
    elif percentage >= 50:
        return "D"
    else:
        return "F"


def is_student_passed(student):
    """Check if a student passed all subjects (marks >= 33 in every subject)."""
    return all(mark >= PASS_MARK for mark in student["marks"].values())


def create_student_record(students, roll, name, raw_marks, file_path=FILE_NAME):
    """
    Validate inputs, calculate total/percentage/grade, save to JSON, and return
    (success, message, student_dict_or_None).
    """
    roll = roll.strip()
    name = name.strip()

    if not roll:
        return False, "Roll number cannot be empty.", None

    if any(s["roll"] == roll for s in students):
        return False, "This roll number already exists!", None

    if not name:
        return False, "Student name cannot be empty.", None

    marks = {}
    for subject in SUBJECTS:
        value = raw_marks.get(subject, "")
        if isinstance(value, str):
            value = value.strip()
            if not value:
                return False, f"Please enter marks for {subject}.", None
        try:
            mark = float(value)
        except (TypeError, ValueError):
            return False, f"Please enter a valid number for {subject}.", None

        if not (0 <= mark <= 100):
            return False, f"Marks for {subject} must be between 0 and 100.", None

        marks[subject] = mark

    total = sum(marks.values())
    percentage = total / len(SUBJECTS)
    grade = calculate_grade(percentage)

    student = {
        "roll": roll,
        "name": name,
        "marks": marks,
        "total": total,
        "percentage": percentage,
        "grade": grade
    }

    students.append(student)
    save_students(students, file_path)
    return True, "Student added successfully!", student


def find_student(students, roll):
    """Find and return a student dictionary by roll number, or None if not found."""
    roll = roll.strip()
    for student in students:
        if student["roll"] == roll:
            return student
    return None


def remove_student(students, roll, file_path=FILE_NAME):
    """Remove a student by roll number and save changes to JSON."""
    student = find_student(students, roll)
    if student is None:
        return False, None
    students.remove(student)
    save_students(students, file_path)
    return True, student


def get_class_summary(students):
    """Calculate overall class statistics, or return None if there are no records."""
    if not students:
        return None

    topper = max(students, key=lambda s: s["percentage"])
    average = sum(s["percentage"] for s in students) / len(students)
    passed = sum(1 for s in students if is_student_passed(s))
    total_students = len(students)

    return {
        "total_students": total_students,
        "average_percentage": average,
        "passed": passed,
        "failed": total_students - passed,
        "topper_name": topper["name"],
        "topper_roll": topper["roll"],
        "topper_percentage": topper["percentage"]
    }


def add_student(students):
    """CLI handler to add a new student."""
    print("\n--- Add New Student ---")

    roll = input("Enter Roll Number: ").strip()
    if not roll:
        print("Roll number cannot be empty.")
        return

    if find_student(students, roll) is not None:
        print("This roll number already exists!")
        return

    name = input("Enter Student Name: ").strip()
    if not name:
        print("Name cannot be empty.")
        return

    marks = {}
    for subject in SUBJECTS:
        while True:
            try:
                mark = float(input(f"Enter marks in {subject}: "))
                if 0 <= mark <= 100:
                    marks[subject] = mark
                    break
                else:
                    print("Marks must be between 0 and 100.")
            except ValueError:
                print("Please enter a valid number.")

    success, message, _ = create_student_record(students, roll, name, marks)
    print(f"\n{message}")


def display_students(students):
    """CLI handler to display all student records."""
    print("\n--- All Student Records ---")

    if not students:
        print("No student records found.")
        return

    for student in students:
        print("\nRoll Number:", student["roll"])
        print("Name:", student["name"])
        print("Marks:", student["marks"])
        print("Total:", student["total"])
        print("Percentage:", round(student["percentage"], 2), "%")
        print("Grade:", student["grade"])


def search_student(students):
    """CLI handler to search for a student by roll number."""
    roll = input("\nEnter Roll Number to Search: ").strip()
    student = find_student(students, roll)

    if student is not None:
        print("\nStudent Found!")
        print("Name:", student["name"])
        print("Roll:", student["roll"])
        print("Marks:", student["marks"])
        print("Percentage:", round(student["percentage"], 2), "%")
        print("Grade:", student["grade"])
        return

    print("Student not found!")


def delete_student(students):
    """CLI handler to delete a student by roll number."""
    roll = input("\nEnter Roll Number to Delete: ").strip()
    deleted, _ = remove_student(students, roll)

    if deleted:
        print("Student deleted successfully!")
    else:
        print("Student not found!")


def class_summary(students):
    """CLI handler to print class performance summary."""
    print("\n--- Class Performance Summary ---")
    summary = get_class_summary(students)

    if summary is None:
        print("No records available.")
        return

    print("Total Students:", summary["total_students"])
    print("Class Average:", round(summary["average_percentage"], 2), "%")
    print("Students Passed:", summary["passed"])
    print("Students Failed:", summary["failed"])

    print("\nClass Topper:", summary["topper_name"])
    print("Topper Percentage:", round(summary["topper_percentage"], 2), "%")


def main():
    students = load_students()

    while True:
        print("\n================================")
        print(" STUDENT MANAGEMENT SYSTEM")
        print("================================")
        print("1. Add Student")
        print("2. Display All Students")
        print("3. Search Student")
        print("4. Delete Student")
        print("5. Class Performance Summary")
        print("6. Exit")

        choice = input("\nEnter your choice: ").strip()

        if choice == "1":
            add_student(students)

        elif choice == "2":
            display_students(students)

        elif choice == "3":
            search_student(students)

        elif choice == "4":
            delete_student(students)

        elif choice == "5":
            class_summary(students)

        elif choice == "6":
            print("Thank you for using the system!")
            break

        else:
            print("Invalid choice! Please try again.")


if __name__ == "__main__":
    main()
