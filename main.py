
import csv
import os

FILE_NAME = "students.csv"


# Load students from CSV file
def load_students():
    students = []

    if os.path.exists(FILE_NAME):
        with open(FILE_NAME, "r", newline="") as file:
            reader = csv.DictReader(file)

            for row in reader:
                students.append(row)

    return students


# Add a new student
def add_student():
    print("\n--- Add Student ---")

    name = input("Enter student name: ").strip()

    if not name:
        print("Error: Name cannot be empty!")
        return

    roll_no = input("Enter roll number: ").strip()

    if not roll_no:
        print("Error: Roll number cannot be empty!")
        return

    # Check duplicate roll number
    students = load_students()

    for student in students:
        if student["roll_no"] == roll_no:
            print("Error: Roll number already exists!")
            return

    # Validate marks
    try:
        marks = float(input("Enter marks (0-100): "))

        if marks < 0 or marks > 100:
            print("Error: Marks must be between 0 and 100!")
            return

    except ValueError:
        print("Error: Please enter valid numeric marks!")
        return

    # Save student in CSV file
    file_exists = os.path.exists(FILE_NAME)

    with open(FILE_NAME, "a", newline="") as file:
        fieldnames = ["name", "roll_no", "marks"]

        writer = csv.DictWriter(
            file, fieldnames=fieldnames
        )

        if not file_exists or os.path.getsize(FILE_NAME) == 0:
            writer.writeheader()

        writer.writerow({
            "name": name,
            "roll_no": roll_no,
            "marks": marks
        })

    print("Student added successfully!")


# View all students
def view_students():
    print("\n--- Student Records ---")

    students = load_students()

    if not students:
        print("No students found.")
        return

    for student in students:
        print("-------------------------")
        print("Name:", student["name"])
        print("Roll Number:", student["roll_no"])
        print("Marks:", student["marks"])


# Search student using roll number
def search_student():
    print("\n--- Search Student ---")

    roll_no = input("Enter roll number: ").strip()

    students = load_students()

    for student in students:
        if student["roll_no"] == roll_no:
            print("\nStudent Found!")
            print("Name:", student["name"])
            print("Roll Number:", student["roll_no"])
            print("Marks:", student["marks"])
            return

    print("Student not found!")


# Main menu
while True:
    print("\n===== STUDENT MANAGEMENT SYSTEM =====")
    print("1. Add Student")
    print("2. View Students")
    print("3. Search Student")
    print("4. Exit")

    choice = input("Enter your choice: ").strip()

    if choice == "1":
        add_student()

    elif choice == "2":
        view_students()

    elif choice == "3":
        search_student()

    elif choice == "4":
        print("Thank you for using Student Management System!")
        break

    else:
        print("Invalid choice! Please try again.")

