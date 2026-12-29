# : Student
class Student:
    def __init__(self, name, marks):
        self.name = name
        self.marks = marks

    def display(self):
        print(f"Student: {self.name}, Marks: {self.marks}")


student1 = Student("Rahul", 85)
student2 = Student("Priya", 92)

student1.display()
student2.display()
