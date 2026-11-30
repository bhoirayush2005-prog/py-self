
import bonus
import threading
import time
import datetime
import random

class company:
    def __init__(self,name):
        self.name = name
        self.bonus_date = datetime.datetime.now()
        self.__salary = 0
        self.otp_bonus=random.randint(999,9999)
    def get_details(self):
        print("NAME : ",self.name)
        print("SALARY :",self.get_sal())
        print("BONUS :",self.calculatebonus())
        print("TOTAL SALARY :",self.total_salary())
        print("Bonus DATE: ",self.bonus_date.strftime("%d-%m-%y"))
        print("otp : ",self.otp_bonus)


    def set_sal(self, salary):
        try:
            if salary <= 0:
                raise ValueError("salary should be more than zero...")
            self.__salary = salary
        except ValueError as e:
            print("error: ",e)
        else:
            print("salary set sucessfully")
            
            

    def get_sal(self):
        return self.__salary
    def total_salary(self):
        return self.__salary + self.calculatebonus()

    def calculatebonus(self):
        return bonus.calculate_bonus(self.__salary)
    def get_report(self):
        print("started generating report")
        time.sleep(5)
        print("report is generated")

emp1 = company("ayush")
emp2 = company("viraj")
emp1.set_sal(-1)
# print(emp1.get_sal())
emp1.set_sal(100000)

emp1.get_details()
t1 = threading.Thread(target=emp1.get_report)
t1.start()
t1.join()
print("program completed")
