import threading
import time
import random
import datetime
import logic

class Patients:
    def __init__(self,pid,pname,dis):
        self.pid=pid
        self.pname= pname
        self.__age = 0
        self.dis = dis 
        self.__c_fee = 0
        self.appointmentid=random.randint(999,99999)
        self.appointmentdate = datetime.datetime.now()

    def get_age(self):
        return self.__age 

    def set_age(self,age):
        try:
            if age <= 0:
                raise ValueError("persons age cannot be less than zero")
            self.__age=age
        except ValueError as E:
            print("ERROR",E)

    def get_fees(self):
        return self.__c_fee

    def set_fees(self,c_fee):
        try:
            if c_fee<=0:
                raise ValueError("cannot be zero")
            self.__c_fee=c_fee
        except ValueError as e:
            print("error",e)

    def get_inclusivefee(self):
        return logic.get_gst(self.__c_fee)

    def details(self):
        print("appoitntment id is : ",self.appointmentid)
        print("appointment date is :",self.appointmentdate.strftime("%d-%m-%y"))
        print("persons token is : ",self.pid)
        print("persons name is : ",self.pname)
        print("persons age is : ",self.__age)
        print("persons disease is : ",self.dis)
        print("fees : ", self.__c_fee)
        print("fees inclusive gst :",self.get_inclusivefee())
        

    def generate_report(self):
        print("generating report")
        time.sleep(3)
        print("report is generated")


P1 = Patients(101, "viraj", "cancer")
P1.set_age(29)
P1.get_age()
P1.set_fees(9800)
P1.get_fees()
t1 = threading.Thread(target=P1.generate_report)
t1.start()
t1.join()
print("printed sucessfully")
P1.details()

