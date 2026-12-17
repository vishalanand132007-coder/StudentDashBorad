from dataclasses import dataclass, asdict
from datetime import datetime
import csv
import json
import pandas as pd


# File names
JSON_FILE = "students.json"
CSV_FILE = "students.csv"


# Lambda function
calculate_average = lambda total, count: total / count


# Dataclass
@dataclass
class Student:
    student_id: str
    name: str
    subjects: dict
    study_date: str
    total_hours: float
    average_hours: float
    status: str


# Function to accept valid study hours
def get_hours(subject):

    while True:
        try:
            value = input(
                f"Enter study hours for {subject} (Press Enter to skip): "
            ).strip()

            if value == "":
                return None

            hours = float(value)

            if hours < 0:
                print("Hours cannot be negative.")
            else:
                return hours

        except ValueError:
            print("Invalid input! Enter a number.")


# Function to validate date
def get_date():

    while True:
        study_date = input(
            "Enter Date (DD-MM-YYYY) (Press Enter to skip): "
        ).strip()

        if study_date == "":
            return None

        try:
            datetime.strptime(study_date, "%d-%m-%Y")
            return study_date

        except ValueError:
            print("Invalid date format!")


# Function to calculate study status
def get_status(total):

    if total >= 9:
        return "Good Study Schedule"

    elif total >= 5:
        return "Moderate Study Schedule"

    else:
        return "Increase Study Hours"


# Function to save student records in JSON
def save_json(students):

    try:
        student_data = [asdict(student) for student in students]

        with open(JSON_FILE, "w") as file:
            json.dump(student_data, file, indent=4)

        print("Student records saved in JSON successfully!")

    except OSError as error:
        print("Error saving JSON file:", error)


# Function to load student records from JSON
def load_json():

    try:
        with open(JSON_FILE, "r") as file:
            student_data = json.load(file)

        students = []

        for record in student_data:
            student = Student(**record)
            students.append(student)

        print("Student records loaded successfully!")

        return students

    except FileNotFoundError:
        print("No existing JSON file found. Starting new records.")
        return []

    except (json.JSONDecodeError, TypeError, KeyError) as error:
        print("Error reading JSON file:", error)
        return []


# Function to add student
def add_student(students):

    print("\n--- ADD STUDENT DETAILS ---")

    student_id = input("Enter Student ID: ").strip()

    if not student_id:
        print("Student ID cannot be empty.")
        return

    for student in students:
        if student.student_id == student_id:
            print("Student ID already exists!")
            return

    name = input(
        "Enter Student Name (Press Enter to skip): "
    ).strip()

    if name == "":
        name = None

    while True:
        try:
            n = int(input("Enter number of subjects: "))

            if n > 0:
                break

            print("Enter at least one subject.")

        except ValueError:
            print("Enter a valid number.")

    subjects = {}

    for i in range(n):

        subject = input(
            f"Enter Subject {i + 1}: "
        ).strip()

        while not subject or subject in subjects:
            print("Subject name cannot be empty or duplicated.")
            subject = input(
                f"Enter Subject {i + 1}: "
            ).strip()

        subjects[subject] = get_hours(subject)

    study_date = get_date()

    # Calculate total and average
    if all(value is not None for value in subjects.values()):

        total = sum(subjects.values())

        average = calculate_average(
            total, len(subjects)
        )

        status = get_status(total)

    else:
        total = None
        average = None
        status = None

    student = Student(
        student_id,
        name,
        subjects,
        study_date,
        total,
        average,
        status
    )

    students.append(student)

    save_json(students)

    print("\nStudent record added successfully!")


# Function to display one student
def display_student(student):

    print("\nStudent ID:", student.student_id)
    print("Student Name:", student.name)
    print("Study Date:", student.study_date)

    print("\nSubject-wise Study Hours:")

    for subject, hours in student.subjects.items():
        print(subject, ":", hours)

    print("Total Hours:", student.total_hours)
    print("Average Hours:", round(student.average_hours, 2))
    print("Study Status:", student.status)

    print("-" * 50)


# Function to view all students
def view_students(students):

    print("\n--- ALL STUDENT RECORDS ---")

    if not students:
        print("No student records available.")
        return

    for student in students:
        display_student(student)


# Function to search student
def search_student(students):

    student_id = input("\nEnter Student ID to search: ").strip()

    for student in students:

        if student.student_id == student_id:
            print("\nStudent Found!")
            display_student(student)
            return

    print("Student record not found.")


# Function to update study hours
def update_student(students):

    student_id = input("\nEnter Student ID to update: ").strip()

    for student in students:

        if student.student_id == student_id:

            print("\nStudent Found!")

            for subject in student.subjects:
                student.subjects[subject] = get_hours(subject)

            student.study_date = get_date()

            if all(value is not None
                   for value in student.subjects.values()):

                student.total_hours = sum(
                    student.subjects.values()
                )

                student.average_hours = calculate_average(
                    student.total_hours,
                    len(student.subjects)
                )

                student.status = get_status(
                    student.total_hours
                )

            else:
                student.total_hours = None
                student.average_hours = None
                student.status = None

            save_json(students)

            print("\nStudent record updated successfully!")
            return

    print("Student record not found.")

# Function to delete student
def delete_student(students):

    student_id = input("\nEnter Student ID to delete: ").strip()

    for student in students:

        if student.student_id == student_id:

            students.remove(student)

            save_json(students)

            print("Student record deleted successfully!")
            return

    print("Student record not found.")


# Function to display class summary
def class_summary(students):

    if not students:
        print("No student records available.")
        return

    valid_students = [
        student for student in students
        if student.total_hours is not None
    ]

    print("\n--- CLASS SUMMARY ---")
    print("Total Students:", len(students))

    if not valid_students:
        print("No complete study-hour records available.")
        return

    total_hours = sum(
        student.total_hours for student in valid_students
    )

    average_hours = total_hours / len(valid_students)

    highest_student = max(
        valid_students,
        key=lambda student: student.total_hours
    )

    print("Students with complete hours:", len(valid_students))
    print("Total Study Hours:", total_hours)
    print("Class Average:", round(average_hours, 2))

    print("\nHighest Study Hours Student:")
    print("Name:", highest_student.name)
    print("Hours:", highest_student.total_hours)

# Function to display good students
def good_students(students):

    result = [
        student.name
        for student in students
        if student.status == "Good Study Schedule"
    ]

    print("\n--- GOOD STUDY SCHEDULE STUDENTS ---")

    if result:
        for name in result:
            print(name)

    else:
        print("No students found.")


# Function to export student records to CSV
def export_csv(students):

    if not students:
        print("No student records available to export.")
        return

    try:
        with open(CSV_FILE, "w", newline="") as file:

            fieldnames = [
                "Student_ID",
                "Name",
                "Subjects",
                "Study_Date",
                "Total_Hours",
                "Average_Hours",
                "Status"
            ]

            writer = csv.DictWriter(file, fieldnames=fieldnames)

            writer.writeheader()

            for student in students:

                record = {
                    "Student_ID": student.student_id,
                    "Name": student.name,
                    "Subjects": json.dumps(student.subjects),
                    "Study_Date": student.study_date,
                    "Total_Hours": student.total_hours,
                    "Average_Hours": student.average_hours,
                    "Status": student.status
                }

                writer.writerow(record)

        print("Student dataset exported to CSV successfully!")

    except OSError as error:
        print("Error exporting CSV file:", error)


# Function to read and display CSV using Pandas
def view_csv_dataset():

    try:
        df = pd.read_csv(CSV_FILE)

        print("\n--- STUDENT DATASET FROM CSV ---")
        print(df)

        print("\nDataset Information:")
        print("Total Records:", len(df))
        print("Total Columns:", len(df.columns))

        print("\nColumn Names:")
        print(df.columns.tolist())

    except FileNotFoundError:
        print("CSV file not found. Export the dataset first.")

    except (pd.errors.EmptyDataError, pd.errors.ParserError) as error:
        print("Error reading CSV file:", error)


# Function to identify and remove duplicate records
def remove_duplicates():
    try:
        df = pd.read_csv(CSV_FILE)
        print("\n--- DUPLICATE RECORD ANALYSIS ---")
        # Find duplicate Student IDs
        duplicates = df[df.duplicated(subset=["Student_ID"])]
        print("\nDuplicate Records:")
        print(duplicates)
        # Count duplicate records
        print("\nTotal Duplicate Records:",
              len(duplicates))
        # Remove duplicate Student IDs
        cleaned_df = df.drop_duplicates(
            subset=["Student_ID"],
            keep="first"
        )
        print("\n--- CLEANED DATASET ---")
        print(cleaned_df)
        print("\nRecords after removing duplicates:",
              len(cleaned_df))
    except FileNotFoundError:
        print("CSV file not found. Export dataset first.")


# Function to read and display JSON using Pandas
def view_json_dataset():

    try:
        df = pd.read_json(JSON_FILE)

        print("\n--- STUDENT DATASET FROM JSON ---")
        print(df)

        print("\nDataset Information:")
        print("Total Records:", len(df))
        print("Total Columns:", len(df.columns))

        print("\nColumn Names:")
        print(df.columns.tolist())

    except FileNotFoundError:
        print("JSON file not found.")

    except (ValueError, TypeError) as error:
        print("Error reading JSON file:", error)


# Main function
def main():

    # Load previous student records
    students = load_json()

    while True:

        print("\n" + "=" * 55)
        print("              STUDENT DASHBOARD")
        print("          Student Study Pattern Tracker")
        print("=" * 55)

        print("1. Add Student Details")
        print("2. View All Students")
        print("3. Search Student by ID")
        print("4. Update Student Study Hours")
        print("5. Delete Student Record")
        print("6. Display Class Summary")
        print("7. Display Students with Good Study Schedule")
        print("8. Export Student Dataset to CSV")
        print("9. View CSV Dataset using Pandas")
        print("10. View JSON Dataset using Pandas")
        print("11. Remove Duplicate Records")
        print("12. Exit")
        choice = input("\nEnter your choice: ").strip()

        if choice == "1":
            add_student(students)

        elif choice == "2":
            view_students(students)

        elif choice == "3":
            search_student(students)

        elif choice == "4":
            update_student(students)

        elif choice == "5":
            delete_student(students)

        elif choice == "6":
            class_summary(students)

        elif choice == "7":
            good_students(students)

        elif choice == "8":
            export_csv(students)

        elif choice == "9":
            view_csv_dataset()

        elif choice == "10":
            view_json_dataset()


        elif choice == "11":
            remove_duplicates()

        elif choice == "12":
            print("\nThank you for using StudentDashBoard!")
            break

        else:
            print("Invalid choice! Please select 1 to 12.")


# Program execution
if __name__ == "__main__":
    main()