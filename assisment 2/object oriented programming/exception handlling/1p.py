
class BankAccount:
    def __init__(self, balance):
        self.balance = balance

    def withdraw(self, amount):
        try:
            if amount > self.balance:
                raise ValueError("Insufficient balance")

            self.balance = self.balance - amount
            print("Withdrawal successful")
            print("Remaining balance:", self.balance)

        except ValueError as e:
            print("Error:", e)


acc = BankAccount(5000)
acc.withdraw(6000)
