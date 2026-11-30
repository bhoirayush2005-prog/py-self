
import bonus

class company:
    def __init__(self,name):
        self.name = name
        self.__salary = 0
    def get_details(self):
        print(self.name)
        print(self.get_sal())
        print(self.calculatebonus())
        print(self.total_salary())

    def set_sal(self, salary):
        try:
            if salary <= 0:
                raise ValueError("salary should be more than zero...")
            self.__salary = salary
        except ValueError as e:
            print("error: ",e)
            
            

    def get_sal(self):
        return self.__salary
    def total_salary(self):
        return self.__salary + self.calculatebonus()

    def calculatebonus(self):
        return bonus.calculate_bonus(self.__salary)

emp1 = company("ayush")
# emp1.set_sal(-1)
# print(emp1.get_sal())
emp1.set_sal(100000)

emp1.get_details()

