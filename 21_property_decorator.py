class Student:
    def __init__(self, marks):
        self._marks = marks

    @property
    def marks(self):
        return self._marks

    @marks.setter
    def marks(self, value):
        if 0 <= value <= 100:
            self._marks = value
        else:
            print("Invalid marks")


student = Student(85)

print("Original marks:", student.marks)

student.marks = 95
print("Updated marks:", student.marks)

student.marks = 150