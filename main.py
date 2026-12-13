import csv
import os

FILE_NAME = "students.csv"
students = []


# Load student records from CSV
def load_students():
    global students

    if os.path.exists(FILE_NAME):
        with open(FILE_NAME, "r", newline="") as file:
            reader = csv.DictReader(file)

            for row in reader:
                students.append({
                    "name": row["name"],
                    "roll_no": row["roll_no"],
                    "marks": float(row["marks"])
                })

        print("Student records loaded successfully!")
    else:
        print("New student database created.")


# Save student records to CSV
def save_students():
    with open(FILE_NAME, "w", newline="") as file:
        fieldnames = ["name", "roll_no", "marks"]

        writer = csv.DictWriter(file, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(students)


# Add student
def add_student():
    print("\n--- Add Student ---")

    name = input("Enter student name: ").strip()
    roll_no = input("Enter roll number: ").strip()

    if not name or not roll_no:
        print("Name and roll number cannot be empty!")
        return

    for student in students:
        if student["roll_no"] == roll_no:
            print("Roll number already exists!")
            return

    try:
        marks = float(input("Enter marks (0-100): "))

        if marks < 0 or marks > 100:
            print("Marks must be between 0 and 100!")
            return

    except ValueError:
        print("Please enter valid numeric marks!")
        return

    student = {
        "name": name,
        "roll_no": roll_no,
        "marks": marks
    }

    students.append(student)
    save_students()

    print("Student added and saved successfully!")


# View students
def view_students():
    print("\n--- Student Records ---")

    if not students:
        print("No students found.")
        return

    for student in students:
        print("-------------------------")
        print("Name:", student["name"])
        print("Roll Number:", student["roll_no"])
        print("Marks:", student["marks"])


# Search student
def search_student():
    print("\n--- Search Student ---")

    roll_no = input("Enter roll number: ").strip()

    for student in students:
        if student["roll_no"] == roll_no:
            print("\nStudent Found!")
            print("Name:", student["name"])
            print("Roll Number:", student["roll_no"])
            print("Marks:", student["marks"])
            return

    print("Student not found!")


# Delete student
def delete_student():
    print("\n--- Delete Student ---")

    roll_no = input("Enter roll number to delete: ").strip()

    for student in students:
        if student["roll_no"] == roll_no:
            students.remove(student)
            save_students()
            print("Student deleted successfully!")
            return

    print("Student not found!")


# Main program
load_students()

while True:
    print("\n========== STUDENT MANAGEMENT SYSTEM ==========")
    print("1. Add Student")
    print("2. View Students")
    print("3. Search Student")
    print("4. Delete Student")
    print("5. Exit")

    choice = input("\nEnter your choice: ").strip()

    if choice == "1":
        add_student()

    elif choice == "2":
        view_students()

    elif choice == "3":
        search_student()

    elif choice == "4":
        delete_student()

    elif choice == "5":
        print("Thank you for using Student Management System!")
        break

    else:
        print("Invalid choice! Please select 1 to 5.")