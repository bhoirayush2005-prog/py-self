
import grade

class Student:
    def __init__(self, name, marks):
        self.name = name
        self.marks = marks

    def calculate_grade(self):
        return grade.get_grade(self.marks)

    def display_details(self):
        print("Name:", self.name)
        print("Marks:", self.marks)
        print("Grade:", self.calculate_grade())


s1 = Student("Ram", 90)

s1.display_details()
