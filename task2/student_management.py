# YuvaIntern Task 2
# Student Management System

students = []


def add_student():
    name = input("Enter student name: ")
    age = input("Enter student age: ")
    course = input("Enter course: ")

    student = {
        "name": name,
        "age": age,
        "course": course
    }

    students.append(student)
    print("Student added successfully!")


def view_students():
    if not students:
        print("No student records found.")
    else:
        print("\nStudent Records:")
        for student in students:
            print("Name:", student["name"])
            print("Age:", student["age"])
            print("Course:", student["course"])
            print("------------------")


def search_student():
    name = input("Enter name to search: ")

    for student in students:
        if student["name"].lower() == name.lower():
            print("Student Found!")
            print(student)
            return

    print("Student not found.")


def delete_student():
    name = input("Enter name to delete: ")

    for student in students:
        if student["name"].lower() == name.lower():
            students.remove(student)
            print("Student deleted successfully!")
            return

    print("Student not found.")


while True:
    print("\n===== STUDENT MANAGEMENT SYSTEM =====")
    print("1. Add Student")
    print("2. View Students")
    print("3. Search Student")
    print("4. Delete Student")
    print("5. Exit")

    try:
        choice = int(input("Enter your choice: "))

        if choice == 1:
            add_student()
        elif choice == 2:
            view_students()
        elif choice == 3:
            search_student()
        elif choice == 4:
            delete_student()
        elif choice == 5:
            print("Thank you for using the system!")
            break
        else:
            print("Invalid choice. Select 1 to 5.")

    except ValueError:
        print("Please enter a valid number.")
