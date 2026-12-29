class Person:
    def show_name(self):
        print("Name: Rahul")


class Student(Person):
    def show_course(self):
        print("Course: Python")


class GraduateStudent(Student):
    def show_degree(self):
        print("Degree: MCA")


student = GraduateStudent()

student.show_name()
student.show_course()
student.show_degree()