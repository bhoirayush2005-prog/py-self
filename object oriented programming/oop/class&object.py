class car:
    def __init__(self,brand,model):
        self.__brand=brand
        self.model=model

    def full_name(self):
        return f"{self.__brand}{self.model}"

    def get_brand(self):
        return self.__brand + "private"

class electric_car(car):   # inheritance basically is using upper class objects in your current class without mentioning everything again using super()
    def __init__(self,brand,model,battry_s):
        super().__init__(brand,model)
        self.battry_s=battry_s


e_car1 = electric_car("tesla","model s","45kwh")
e_car2 = electric_car("tesla","model y","90kwh")

# print(e_car1.model)
# print(e_car2.full_name())
# print(e_car1.__brand)
# print(e_car1.get_brand())


    

my_car = car("toyota","corolla")
my_cars = car("merc","eclass")
# print(my_car.brand)
# print(my_cars.model)
# print(e_car1.full_name())

