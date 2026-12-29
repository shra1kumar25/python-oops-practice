class Address:
    def __init__(self, city):
        self.city = city


class Student:
    def __init__(self, name, city):
        self.name = name
        self.address = Address(city)

    def show_details(self):
        print(f"Student: {self.name}")
        print(f"City: {self.address.city}")


student = Student("Rahul", "Hyderabad")
student.show_details()