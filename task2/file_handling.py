
# YuvaIntern Task 2
# Python File Handling

# Create and write a file
with open("student.txt", "w") as file:
    file.write("Name: Sai Skandan\n")
    file.write("Course: B.Tech AIML\n")
    file.write("Internship: Python Developer\n")

print("File created and written successfully!")

# Read the file
with open("student.txt", "r") as file:
    content = file.read()

print("\nFile Content:")
print(content)

# Append new information
with open("student.txt", "a") as file:
    file.write("Task: Core Concepts and Skills\n")

print("New information appended successfully!")

# Read updated content
with open("student.txt", "r") as file:
    updated_content = file.read()

print("\nUpdated File Content:")
print(updated_content)
