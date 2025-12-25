
# Student Management System - Beginner Python Project

students = {}

def menu():
    print("\n----- Student Management System -----")
    print("1. Add Student")
    print("2. View Students")
    print("3. Update Student Marks")
    print("4. Delete Student")
    print("5. Exit")

def add_student():
    sid = int(input("Enter student ID: "))
    if sid in students:
        print("Student ID already exists!")
    else:
        name = input("Enter student name: ")
        marks = int(input("Enter marks: "))
        students[sid] = {"name": name, "marks": marks}
        print("Student added successfully!")

def view_students():
    if not students:
        print("No students found.")
    else:
        print("\nStudent List:")
        for sid, details in students.items():
            print(f"ID: {sid}, Name: {details['name']}, Marks: {details['marks']}")

def update_marks():
    sid = int(input("Enter student ID to update: "))
    if sid in students:
        new_marks = int(input("Enter new marks: "))
        students[sid]["marks"] = new_marks
        print("Marks updated successfully!")
    else:
        print("Student not found!")

def delete_student():
    sid = int(input("Enter student ID to delete: "))
    if sid in students:
        del students[sid]
        print("Student deleted successfully!")
    else:
        print("Student not found!")

# Main Program
while True:
    menu()
    choice = input("Enter your choice: ")

    if choice == "1":
        add_student()
    elif choice == "2":
        view_students()
    elif choice == "3":
        update_marks()
    elif choice == "4":
        delete_student()
    elif choice == "5":
        print("Thank you! Program exited.")
        break
    else:
        print("Invalid choice! Please try again.")