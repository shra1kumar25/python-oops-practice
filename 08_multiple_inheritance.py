class Academic:
    def show_marks(self):
        print("Marks: 85")


class Sports:
    def show_sports_score(self):
        print("Sports Score: 90")


class Student(Academic, Sports):
    def show_name(self):
        print("Name: Rahul")


student = Student()

student.show_name()
student.show_marks()
student.show_sports_score()
