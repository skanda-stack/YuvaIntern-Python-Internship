
# YuvaIntern Task 2
# Student Management System with JSON Storage

import json
import os

FILE_NAME = "students.json"


def load_students():
    if os.path.exists(FILE_NAME):
        try:
            with open(FILE_NAME, "r") as file:
                return json.load(file)
        except json.JSONDecodeError:
            print("Warning: Invalid JSON file. Starting with empty records.")

    return []


def save_students():
    with open(FILE_NAME, "w") as file:
        json.dump(students, file, indent=4)


students = load_students()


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
    save_students()
    print("Student saved successfully!")


def view_students():
    if not students:
        print("No student records found.")
        return

    for student in students:
        print("\nName:", student["name"])
        print("Age:", student["age"])
        print("Course:", student["course"])


def search_student():
    name = input("Enter name to search: ")

    for student in students:
        if student["name"].lower() == name.lower():
            print("Student found:", student)
            return

    print("Student not found.")


def delete_student():
    name = input("Enter name to delete: ")

    for student in students:
        if student["name"].lower() == name.lower():
            students.remove(student)
            save_students()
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
            print("Exiting program...")
            break
        else:
            print("Invalid choice.")

    except ValueError:
        print("Please enter a valid number.")
