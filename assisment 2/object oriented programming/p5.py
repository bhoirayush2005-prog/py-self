# 1. Create a separate module named grade.py containing a function get_grade(marks) that returns the grade:
# - Marks 90 or above: A
# - Marks 75–89: B
# - Marks 60–74: C
# - Below 60: D
# 2. Create a Student class with:
# - Roll number
# - Student name
# - Private variable __marks
# - Registration date using the datetime module.
# 3. Create a setter method to assign marks. Marks must be between 0 and 100. If invalid marks are entered, raise a ValueError.

# 4. Create a getter method to access private marks.

# 5. Create a method display_details() that displays student information and grade using the separate grade.py module.

# 6. Create a College class that stores multiple Student objects in a list.

# 7. Use exception handling with try and except to handle invalid marks.

# 8. Create at least two student objects, add them to the college, and display their details.

import grade1
import datetime
import time
import threading

class student:
    def __init__(self,r_no,name):
        self.r_no=r_no
        self.name=name
        self.__marks=0
        self.registration_date = datetime.datetime.now()

    def set_marks(self,marks):
        try:
            if marks < 0 or marks >100:
                raise ValueError ("marks cannot be zero or less than zero and not more than 100")
            self.__marks = marks
        except ValueError as e:
            print("Error: ",e)
        
    def get_marks(self):
        return self.__marks
    
    def calculategrades(self):
        return grade1.get_grade(self.__marks)
    
    def details(self):
        print("roll number : ",self.r_no)
        print("name : ",self.name)
        print("marks : ",self.get_marks())
        print("grades : ",self.calculategrades())
        print("registation time : ",self.registration_date.strftime("%d-%m-%y"))

    def generate_report(self):
        print("report is generating")
        time.sleep(3)
        print("report is sucessfully generated")



s1= student(101,"name")
s1.set_marks(92)
s1.details()
s2=student(102,"name2")
s2.set_marks(89)
s2.details()

t1=threading.Thread(target=s1.generate_report())
t1.start()
t1.join()
print("program completed")