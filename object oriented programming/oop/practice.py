class Student:
    def __init__(self,roll_no,name):
        self.roll_no = roll_no
        self.name = name


    def Details(self):
        return f"{self.roll_no} {self.name}"

class Course(Student):
    def __init__(self,roll_no,name,course):
        super().__init__(roll_no,name)
        self.course = course


s3=Course(12,"ram","mca")

# s1 = Student(10,"ayush")
# s2 = Student(11,"viraj")
# print(s1.name)
# print(s1.Details())

print(s3.Details())