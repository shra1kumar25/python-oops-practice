# Example 1: Student
class Student:
    college_name = "KXN College"

    def __init__(self, name):
        self.name = name

    @classmethod
    def change_college(cls, new_name):
        cls.college_name = new_name

    def display(self):
        print(f"{self.name} - {self.college_name}")


student1 = Student("Rahul")
student2 = Student("Priya")

student1.display()
student2.display()

Student.change_college("OCNORA College")
student1.display()
student2.display()
