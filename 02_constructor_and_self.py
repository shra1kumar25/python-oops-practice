# Student
class Student:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def display(self):
        print(f"Student: {self.name}, Age: {self.age}")


student1 = Student("Rahul", 21)
student1.display()
