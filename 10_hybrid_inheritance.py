class Person:
    def show_name(self):
        print("Name: Rahul")


class Student(Person):
    def show_course(self):
        print("Course: Python")


class Employee(Person):
    def show_department(self):
        print("Department: IT")


class Intern(Student, Employee):
    def show_duration(self):
        print("Internship: 6 months")


intern = Intern()

intern.show_name()
intern.show_course()
intern.show_department()
intern.show_duration()