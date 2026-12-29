class Person:
    def __init__(self, name):
        self.name = name

    def show_name(self):
        print(f"Name: {self.name}")


class Student(Person):
    def __init__(self, name, marks):
        super().__init__(name)
        self.marks = marks

    def show_details(self):
        super().show_name()
        print(f"Marks: {self.marks}")


student = Student("Sravan", 85)
student.show_details()