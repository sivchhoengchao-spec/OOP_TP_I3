from abc import ABC , abstractmethod
class BankAccount(ABC):

    def __init__(self, balance):
        self.balance = balance

    @abstractmethod
    def deposit(self, amount):
        pass

    @ abstractmethod
    def withdraw(self,amount):
        pass

    def check_balance(self):
        return self.balance

class SavingAccount(BankAccount):

    def deposit(self, amount):
       
        if amount <= 0:
            print("Invalid deposit amount!")
        else:
            self.balance += amount
            print("Deposit successful!")

    def withdraw(self, amount):

        if amount <= 0:
            print("Invalid withdrawal amount!")
        elif amount > self.balance:
            print("Insufficient balance!")
        else:
            self.balance -= amount
            print("Withdrawal successful!")

class CurrentAccount(BankAccount):

    def deposit(self, amount):
        if amount <= 0:
            print("Invalid deposit amount!")
        else:
            self.balance += amount
            print("Deposit successful!")

    def withdraw(self, amount):
        if amount <= 0:
            print("Invalid withdrawal amount!")
        elif amount > self.balance:
            print("Insufficient balance!")
        else:
            self.balance -= amount
            print("Withdrawal successful!")

saving = SavingAccount(1000)
current = CurrentAccount(2000)


# Saving Account
print("===== Saving Account =====")

saving.deposit(500)
saving.withdraw(200)

print("Balance:", saving.check_balance())


# Current Account
print("\n===== Current Account =====")

current.deposit(1000)
current.withdraw(500)

print("Balance:", current.check_balance())
