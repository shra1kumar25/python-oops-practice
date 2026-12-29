from abc import ABC, abstractmethod


class Person(ABC):
    @abstractmethod
    def show_details(self):
        pass


class Student(Person):
    def show_details(self):
        print("Student: Rahul, Marks: 85")


student = Student()
student.show_details()