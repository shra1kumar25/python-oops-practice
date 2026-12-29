class Student:
    def show_details(self):
        print("Student: Rahul, Marks: 85")


class Employee:
    def show_details(self):
        print("Employee: Arun, Salary: 50000")


def display_details(person):
    person.show_details()


student = Student()
employee = Employee()

display_details(student)
display_details(employee)