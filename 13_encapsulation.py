class Student:
    def __init__(self):
        self.name = "Rahul"          # Public
        self._marks = 85             # Protected (convention)
        self.__password = "demo_password"
    def show_details(self):
        print(f"Name: {self.name}")
        print(f"Marks: {self._marks}")


student = Student()
student.show_details()
