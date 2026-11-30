class Bank:
    def __init__(self,id,name):
        self.id = id
        self.name = name
        self.__balance = 0

    def all_details(self):
        print("ID: ",self.id)
        print("NAME: ",self.name)

    def set_balance(self, balance):
        if type(balance) is int and balance >= 0:
            self.__balance = balance
        else:
            print("INVALID!!")

    def get_balance(self):
        return self.__balance

c1=Bank(10,"ayush")
c2=Bank(20,"viraj")

c1.set_balance(9870)
c1.all_details()
print("balance:: ",c1.get_balance())
c2.set_balance(987)
c2.all_details()

print("balance::",c2.get_balance())
