class Department:
    def __init__(self, name):
        self.name = name


class Employee:
    def __init__(self, name, department):
        self.name = name
        self.department = department

    def show_details(self):
        print(f"Employee: {self.name}")
        print(f"Department: {self.department.name}")


department = Department("Engineering")

employee1 = Employee("Arun", department)
employee2 = Employee("Sneha", department)

employee1.show_details()
employee2.show_details()