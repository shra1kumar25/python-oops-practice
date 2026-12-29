class Person:
    def show_name(self, name):
        print(f"Name: {name}")


class Student(Person):
    def show_marks(self, marks):
        print(f"Marks: {marks}")


student = Student()
student.show_name("Rahul")
student.show_marks(85)
