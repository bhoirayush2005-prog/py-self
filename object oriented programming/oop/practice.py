# class Student:
#     def __init__(self,roll_no,name):
#         self.roll_no = roll_no
#         self.name = name


#     def Details(self):
#         return f"{self.roll_no} {self.name}"

# class Course(Student):
#     def __init__(self,roll_no,name,course):
#         super().__init__(roll_no,name)
#         self.course = course


# s3=Course(12,"ram","mca")

# # s1 = Student(10,"ayush")
# # s2 = Student(11,"viraj")
# # print(s1.name)
# # print(s1.Details())

# print(s3.Details())





class Student:
    def __init__(self,roll_n,name):
        self.roll_n=roll_n
        self.__name=name

    def fullname(self):
        return f"{self.roll_n}{self.__name}"

    def get_name(self):
        return self.__name

class Subject(Student):
    def __init__(self,roll_n,name,subject):
        super().__init__(roll_n,name)
        self.subject=subject

s1 = Student(101,"ayush_b")
s2 = Student(102,"viraj_d")
s3 = Student(103,"sumit_d")
s4 = Subject(104,"ashitosh","maths")
# print(s1.fullname())
# print(s1.get_name())
# print(s4.fullname())
print(s4.get_name())