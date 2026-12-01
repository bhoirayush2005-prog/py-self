
from transaction1 import calculate_charges
from datetime import datetime
import random
import threading
import time


class BankAccount:
    def __init__(self, acc_no, name, balance):
        if acc_no <= 0:
            raise ValueError("Invalid account number")
        if balance < 0:
            raise ValueError("Negative balance not allowed")

        self.acc_no = acc_no
        self.name = name
        self.__balance = balance
        self.opening_date = datetime.now()

    def get_balance(self):
        return self.__balance

    def set_balance(self, amount):
        if amount < 0:
            raise ValueError("Invalid balance")
        self.__balance = amount

    def deposit(self, amount):
        if amount <= 0:
            raise ValueError("Invalid deposit")
        self.__balance += amount

    def withdraw(self, amount):
        if amount <= 0:
            raise ValueError("Invalid amount")
        if amount > self.__balance:
            raise ValueError("Insufficient balance")

        charges = calculate_charges(amount)
        total = amount + charges

        if total > self.__balance:
            raise ValueError("Insufficient balance for charges")

        self.__balance -= total
        print("Transaction ID:", random.randint(1000, 9999))
        print("Charges:", charges)

    def display(self):
        print(self.acc_no, self.name, self.__balance)


class SavingsAccount(BankAccount):
    def __init__(self, acc_no, name, balance, rate):
        super().__init__(acc_no, name, balance)
        self.rate = rate

    def display(self):
        super().display()
        print("Interest Rate:", self.rate)


class Bank:
    def __init__(self):
        self.accounts = []

    def add_account(self, account):
        self.accounts.append(account)

    def display_all(self):
        for a in self.accounts:
            a.display()


try:
    a1 = BankAccount(101, "Rahul", 10000)
    a2 = SavingsAccount(102, "Amit", 20000, 5)

    bank = Bank()
    bank.add_account(a1)
    bank.add_account(a2)

    a1.deposit(2000)
    a1.withdraw(1000)

    bank.display_all()

except ValueError as e:
    print("Error:", e)


def report():
    print("Generating bank report...")
    time.sleep(2)
    bank.display_all()


t = threading.Thread(target=report)
t.start()
t.join()
