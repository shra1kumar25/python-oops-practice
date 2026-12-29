class Student:
    def __init__(self, marks):
        self.__marks = marks

    def get_marks(self):
        return self.__marks

    def set_marks(self, marks):
        if 0 <= marks <= 100:
            self.__marks = marks
        else:
            print("Invalid marks")


student = Student(85)

print("Original marks:", student.get_marks())

student.set_marks(95)
print("Updated marks:", student.get_marks())

student.set_marks(150)