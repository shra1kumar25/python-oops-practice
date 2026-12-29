# : Student
class Student:
    @staticmethod
    def check_result(marks):
        if marks >= 40:
            print("Student passed")
        else:
            print("Student failed")


Student.check_result(85)
Student.check_result(30)
