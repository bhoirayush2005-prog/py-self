import threading
import random
import datetime
import discount
import time
class Order:
    def __init__(self,cid,cname,oamount):
        if cid <= 0:
            raise ValueError ("id cannot be zero")
        self.cid=cid
        self.cname=cname
        self.__oamount=oamount
        self.orderdatetime=datetime.datetime.now()
        self.transactionalid=random.randint(999,9999)

    def details(self):
        print("transactional id :",self.transactionalid)
        print("customer id is : ",self.cid)
        print("customer name is : " ,self.cname)
        print("customer order amount is " , self.get_oamount())
        print("order date: ",self.orderdatetime.strftime("%d-%m-%y"))
        print("discounted amount : ",self.discounted_amt())

    def set_oamount(self,oamount):
        try:
            if oamount <= 0:
                raise ValueError ("amount cannot be zero or less than zero")
            self.__oamount = oamount
        except ValueError as e:
            print(e)

    def get_oamount(self):
        return self.__oamount

    def payment(self,oamount):
        try:
            if oamount <= 0:
                raise ValueError ("amount cannot be zero")
            if oamount > self.__oamount:
                raise ValueError ("insuffient balance")
        except ValueError as e:
            print(e)
        else:
            self.__oamount -= oamount
            print("payment sucessfull")

    def refund(self,oamount):
        try:
            if oamount <= 0:
                raise ValueError ("invalid refund amount")
        except ValueError as e:
            print(e)
        else:
            self.__oamount += oamount
            print("refund sucessfull")

    def discounted_amt(self):
        return discount.discount(self.get_oamount())

    def generate(self):
        print("generating")
        time.sleep(2)
        print("generated")

class premiumorders(Order):
    def __init__(self,cid,cname,oamount,membership):
        super().__init__(cid,cname,oamount)
        self.membership=membership

    def details(self):
        super().details()
        print("membership ",self.membership)
        print("you have unloacked free delivery")

o1 = Order(101, "Ayush", 5000)

o2 = premiumorders(102, "Rahul", 8000, "Gold")

o1.set_oamount(6000)

o1.payment(1000)

o2.refund(500)

# Multithreading

t1 = threading.Thread(target=o1.generate)

t1.start()

t1.join()

# Display all orders

o1.details()