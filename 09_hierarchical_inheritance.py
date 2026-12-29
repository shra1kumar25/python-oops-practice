class Person:
    def show_name(self):
        print("Name: Rahul")


class Student(Person):
    def show_marks(self):
        print("Marks: 85")


class Employee(Person):
    def show_salary(self):
        print("Salary: 50000")


student = Student()
student.show_name()
student.show_marks()

employee = Employee()
employee.show_name()
employee.show_salary()