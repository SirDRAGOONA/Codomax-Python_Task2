"""
TASK 2: FUNCTIONS, FILES AND EXCEPTION HANDLING
Project: Student Record Management System

Features:
- Add, view, search, update and delete student records (CRUD)
- Store records in CSV or JSON format
- Input validation and exception handling
- Demonstrations of functions, lambda functions and list comprehensions

Run:
    python student_record_management.py

Choose CSV or JSON when prompted. The selected file is created automatically.
"""

import csv
import json
from pathlib import Path

CSV_FILE = Path("students.csv")
JSON_FILE = Path("students.json")
FIELDS = ["student_id", "name", "age", "course", "marks"]


# ------------------------- FILE HANDLING -------------------------

def load_records(storage_format):
    """Load student records from a CSV or JSON file."""
    try:
        if storage_format == "csv":
            if not CSV_FILE.exists():
                return []
            with CSV_FILE.open("r", newline="", encoding="utf-8") as file:
                return list(csv.DictReader(file))

        if storage_format == "json":
            if not JSON_FILE.exists():
                return []
            with JSON_FILE.open("r", encoding="utf-8") as file:
                data = json.load(file)
                if not isinstance(data, list):
                    raise ValueError("JSON data must contain a list of records.")
                return data

        raise ValueError("Unsupported storage format.")

    except json.JSONDecodeError as error:
        print(f"Could not read JSON data: {error}")
        return []
    except OSError as error:
        print(f"File reading error: {error}")
        return []


def save_records(records, storage_format):
    """Save all student records to the selected file."""
    try:
        if storage_format == "csv":
            with CSV_FILE.open("w", newline="", encoding="utf-8") as file:
                writer = csv.DictWriter(file, fieldnames=FIELDS)
                writer.writeheader()
                writer.writerows(records)

        elif storage_format == "json":
            with JSON_FILE.open("w", encoding="utf-8") as file:
                json.dump(records, file, indent=4)

        else:
            raise ValueError("Unsupported storage format.")

        return True

    except OSError as error:
        print(f"File writing error: {error}")
        return False


# ------------------------- VALIDATION -------------------------

def get_non_empty_text(prompt):
    """Read text and reject empty values."""
    while True:
        value = input(prompt).strip()
        if value:
            return value
        print("This field cannot be empty.")


def get_integer(prompt, minimum=0, maximum=120):
    """Read and validate an integer within a range."""
    while True:
        try:
            value = int(input(prompt))
            if minimum <= value <= maximum:
                return value
            print(f"Enter a value from {minimum} to {maximum}.")
        except ValueError:
            print("Invalid input. Please enter a whole number.")


def get_marks(prompt):
    """Read marks as a number between 0 and 100."""
    while True:
        try:
            value = float(input(prompt))
            if 0 <= value <= 100:
                return value
            print("Marks must be between 0 and 100.")
        except ValueError:
            print("Invalid input. Enter a numeric value.")


# ------------------------- CRUD OPERATIONS -------------------------

def add_student(records):
    """Create a new student record."""
    student_id = get_non_empty_text("Enter student ID: ")

    if any(record["student_id"] == student_id for record in records):
        print("A student with this ID already exists.")
        return records

    student = {
        "student_id": student_id,
        "name": get_non_empty_text("Enter student name: "),
        "age": get_integer("Enter age: ", 1, 120),
        "course": get_non_empty_text("Enter course: "),
        "marks": get_marks("Enter marks (0-100): "),
    }

    records.append(student)
    print("Student record added successfully.")
    return records


def display_students(records):
    """Display all student records."""
    if not records:
        print("No student records found.")
        return

    print("\n" + "-" * 78)
    print(f"{'ID':<14}{'Name':<22}{'Age':<8}{'Course':<20}{'Marks':<8}")
    print("-" * 78)

    for student in records:
        print(
            f"{student['student_id']:<14}"
            f"{student['name']:<22}"
            f"{student['age']:<8}"
            f"{student['course']:<20}"
            f"{float(student['marks']):<8.2f}"
        )
    print("-" * 78)


def search_student(records):
    """Search for a student by ID."""
    student_id = get_non_empty_text("Enter student ID to search: ")
    student = next(
        (record for record in records if record["student_id"] == student_id),
        None
    )

    if student:
        print("Record found:", student)
    else:
        print("Student record not found.")


def update_student(records):
    """Update an existing student's details."""
    student_id = get_non_empty_text("Enter student ID to update: ")

    for student in records:
        if student["student_id"] == student_id:
            print("Leave a field blank to keep its current value.")

            name = input(f"Name [{student['name']}]: ").strip()
            age = input(f"Age [{student['age']}]: ").strip()
            course = input(f"Course [{student['course']}]: ").strip()
            marks = input(f"Marks [{student['marks']}]: ").strip()

            if name:
                student["name"] = name
            if age:
                try:
                    new_age = int(age)
                    if not 1 <= new_age <= 120:
                        raise ValueError
                    student["age"] = new_age
                except ValueError:
                    print("Invalid age. Existing age retained.")
            if course:
                student["course"] = course
            if marks:
                try:
                    new_marks = float(marks)
                    if not 0 <= new_marks <= 100:
                        raise ValueError
                    student["marks"] = new_marks
                except ValueError:
                    print("Invalid marks. Existing marks retained.")

            print("Update operation completed.")
            return records

    print("Student record not found.")
    return records


def delete_student(records):
    """Delete a student record after confirmation."""
    student_id = get_non_empty_text("Enter student ID to delete: ")

    for index, student in enumerate(records):
        if student["student_id"] == student_id:
            confirmation = input(
                f"Delete {student['name']}? (y/n): "
            ).strip().lower()

            if confirmation == "y":
                records.pop(index)
                print("Student record deleted.")
            else:
                print("Deletion cancelled.")
            return records

    print("Student record not found.")
    return records


# ------------------------- PYTHON CONCEPT DEMONSTRATIONS -------------------------

def demonstrate_lambda_and_comprehension(records):
    """Demonstrate lambda functions and list comprehensions."""
    if not records:
        print("Add records first to view this report.")
        return

    # List comprehension: select students scoring 50 or more.
    passed_students = [
        student for student in records
        if float(student["marks"]) >= 50
    ]

    # Lambda function: sort records by marks in descending order.
    ranked_students = sorted(
        records,
        key=lambda student: float(student["marks"]),
        reverse=True
    )

    print("\nStudents with marks >= 50:")
    for student in passed_students:
        print(student["name"], "-", student["marks"])

    print("\nStudents ranked by marks:")
    for student in ranked_students:
        print(student["name"], "-", student["marks"])


def choose_format():
    """Ask the user to select CSV or JSON storage."""
    while True:
        choice = input("Choose storage format (csv/json): ").strip().lower()
        if choice in {"csv", "json"}:
            return choice
        print("Please enter csv or json.")


def main():
    """Run the Student Record Management System."""
    print("STUDENT RECORD MANAGEMENT SYSTEM")
    storage_format = choose_format()
    records = load_records(storage_format)

    while True:
        print("\n1. Add student")
        print("2. View all students")
        print("3. Search student")
        print("4. Update student")
        print("5. Delete student")
        print("6. Show passed students and ranking")
        print("7. Save and exit")

        try:
            choice = input("Enter your choice (1-7): ").strip()

            if choice == "1":
                records = add_student(records)
            elif choice == "2":
                display_students(records)
            elif choice == "3":
                search_student(records)
            elif choice == "4":
                records = update_student(records)
            elif choice == "5":
                records = delete_student(records)
            elif choice == "6":
                demonstrate_lambda_and_comprehension(records)
            elif choice == "7":
                if save_records(records, storage_format):
                    print(f"Records saved. Data file: "
                          f"{CSV_FILE if storage_format == 'csv' else JSON_FILE}")
                break
            else:
                print("Invalid menu choice. Select 1 to 7.")

        except (KeyboardInterrupt, EOFError):
            print("\nInput interrupted.")
            if input("Save before exit? (y/n): ").strip().lower() == "y":
                save_records(records, storage_format)
            break
        finally:
            # The finally block executes after each menu operation.
            pass


if __name__ == "__main__":
    main()
