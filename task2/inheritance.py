
# Python Inheritance

class Person:

    def __init__(self, name):
        self.name = name

    def show_name(self):
        print("Name:", self.name)


class Student(Person):

    def study(self):
        print(self.name, "is studying Python")


student = Student("Sai Skandan")

student.show_name()
student.study()
