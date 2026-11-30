
import grade

class Student:
    
    def __init__(self,name,roll_no):
        self.name = name
        self.roll_no = roll_no
        self.__marks = 0

    # def details(self):
    #     print("NAME: ",self.name)
    #     print("ROLL_NO: ",self.roll_no)
    #     print("MARKS: ",self.__marks)

    def set_marks(self,marks):
        try:
            if marks <= 0 or marks>= 100:
                raise ValueError("marks connot be less than zero or greater than 100")
            self.__marks = marks
            print("marks succesfull inserted")
        except ValueError as e:
            print("Error :",e)
    def get_marks(self):
        return self.__marks

    def calculategrade(self):
         return grade.get_grades(self.get_marks())
    
    def details(self):
            print("NAME: ",self.name)
            print("ROLL_NO: ",self.roll_no)
            print("MARKS: ",self.get_marks())
            print("grade: ",self.calculategrade())
    
# s1 = Student("ayush",101,)
# s2 = Student("viraj",1)



# s1.set_marks(99)
# s1.details()
# s2.set_marks(70)

# # print(s1.get_marks())
# # print(s2.get_marks())

# # print(s1.details())
# s2.details()

name = input("enter student name: ")
roll_no = int(input("enter roll number: "))
__marks = int(input("enter the marks: "))
s1 = Student(name,roll_no)
s2 = Student(name,roll_no)
s1.details()