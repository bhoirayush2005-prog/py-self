
import bonus

class company:
    def __init__(self,name):
        self.name = name
        self.__salary = 0
    def get_details(self):
        print(self.name)
        print(self.get_sal())
        print(self.calculatebonus())

    def set_sal(self,salary):
        if salary >= 0:
            self.__salary = salary
        else:
            print("input salary is invallid")

    def get_sal(self):
        return self.__salary

    def calculatebonus(self):
        return bonus.calculate_bonus(self.__salary)

emp1 = company("ayush")
emp1.set_sal(91000)
# print(emp1.get_sal())

emp1.get_details()

