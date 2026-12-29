class Person:
    def show_role(self):
        print("Person role")


class Student(Person):
    def show_role(self):
        print("Student role")


class Employee(Person):
    def show_role(self):
        print("Employee role")


class Intern(Student, Employee):
    pass


intern = Intern()

intern.show_role()

print(Intern.mro())