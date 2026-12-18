
# YuvaIntern Task 2
# Object-Oriented Programming

# Creating a class
class Student:

    # Constructor
    def __init__(self, name, age, course):
        self.name = name
        self.age = age
        self.course = course

    # Method
    def display_details(self):
        print("Student Name:", self.name)
        print("Age:", self.age)
        print("Course:", self.course)

    def introduce(self):
        print("Hello! My name is", self.name)


# Creating objects
student1 = Student("Sai Skandan", 17, "B.Tech AIML")
student2 = Student("Rahul", 19, "B.Tech CSE")

# Calling methods
student1.display_details()
student1.introduce()

print("\nSecond Student:")
student2.display_details()
