class Person:
    def show_role(self):
        print("I am a person")


class Student(Person):
    def show_role(self):
        print("I am a student")


class Employee(Person):
    def show_role(self):
        print("I am an employee")


student = Student()
employee = Employee()

student.show_role()
employee.show_role()