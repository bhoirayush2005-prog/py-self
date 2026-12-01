# A bank wants to develop a system to manage customer accounts, deposits, withdrawals and transaction reports.
# Easy (8 Marks)
# 1. Create a BankAccount class with a constructor to initialize Account Number, Customer Name and Balance. (4)

# 2. Create two BankAccount objects and display their account details using a method. (4)
# Moderate (20 Marks)
# 3. Implement getter and setter methods for balance using encapsulation. (4)

# 4. Create methods for deposit and withdrawal. The withdrawal should not be allowed if the balance is insufficient. (4)

# 5. Create a Bank container class to store multiple BankAccount objects and display all accounts. (4)

# 6. Handle exceptions for negative deposit amounts, invalid account numbers and insufficient balance. (4)

# 7. Use datetime to store the account opening date and random to generate a unique transaction ID. (4)
# Difficult (12 Marks)
# 8. Create a transaction.py module containing a function to calculate transaction charges (2% of the transaction amount) and import it into the main program. (4)

# 9. Create a SavingsAccount class that inherits from BankAccount and overrides the display method to include interest rate. (4)

# 10. Create a thread to generate a transaction report using threading, sleep() and join(). (4)

import datetime
import threading
import random
import transaction
import time

class Bankaccount:
    def __init__(self,acc_no,cust_name,balance):
        self.acc_no=acc_no
        self.cust_name = cust_name
        self.__balance = balance
        self.acc_opening = datetime.datetime.now()

    def set_balance(self,amount):
        try:
            if amount < 0:
                raise ValueError("balance should be more than zero...")
            self.__balance = amount
        except ValueError as e:
            print("error: ",e)
        else:
            print("balance set sucessfully")
            
    def get_balance(self):
        return self.__balance
    
    def deposit(self,amount):
        if amount > 0 :
            self.__balance += amount
            print("balance deposit sucessfully")
        else:
            print("amount is not enough")

    def withdrawl(self,amount):
        try:
            if amount <= 0:
                raise ValueError("cannot withdrwal amount cannot be negative or zero")
            elif amount > self.__balance:
                raise ValueError("insufficient balance")
        except ValueError as e:
            print(e)
        else:
            self.__balance -= amount
            return self.__balance
    def get_charges(self):
        return transaction.get_charges(self.__balance)
    def get_report(self):
        print("generating report")
        time.sleep(2)
        print("report generation sucessfull")
        print("execution completed")

            
        

    def display(self):
        print("ACC NO : ",self.acc_no)
        print("CUST NAME : ",self.cust_name)
        print("BALANCE : ",self.get_balance())
        print("ACC OPENING TIME: ",self.acc_opening.strftime("%d-%m-%y"))
        print("TRANSACTION ID : ",random.randint(9999,99999))
        print("interest rate : ",self.get_charges())

class savingacc(Bankaccount):
    def __init__(self,acc_no,cust_name,balance,intrest):
        super().__init__(acc_no,cust_name,balance)
        self.intrest = intrest
    def display(self):
        super().display()
        print("inetrest rate : ",self.intrest)

c1 = Bankaccount(12345,"ayush",9000)


c1.set_balance(9000)

t1 = threading.Thread(target=c1.get_report)


t1.start()

t1.join()
c1.deposit(1000)
c1.withdrawl(5500)

c1.display()

