class Student:
    def __init__(self, name, marks):
        self.name = name
        self.marks = marks

    def __str__(self):
        return f"Student: {self.name}, Marks: {self.marks}"

    def __repr__(self):
        return f"Student('{self.name}', {self.marks})"


student = Student("Rahul", 85)

print(student)
print(repr(student))