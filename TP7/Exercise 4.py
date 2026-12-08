class Account:

    def __init__(self, owner, balance):
        self.owner = owner
        self.balance = balance

    def deposit(self, amount):
        self.balance += amount
        print(f"Deposited: {amount}")
        print(f"New Balance: {self.balance}")

    def withdraw(self, amount):
        if amount <= self.balance:
            self.balance -= amount
            print(f"Withdrawn: {amount}")
            print(f"New Balance: {self.balance}")
        else:
            print("Insufficient balance!")

class SavingsAccount(Account):

    def __init__(self, owner, balance, interest_rate):
        super().__init__(owner, balance)
        self.interest_rate = interest_rate

    def calculate_interest(self):
        interest = self.balance * self.interest_rate / 100
        return interest

class CurrentAccount(Account):

    def __init__(self, owner, balance, overdraft_limit):
        super().__init__(owner, balance)
        self.overdraft_limit = overdraft_limit

    # Override withdraw()
    def withdraw(self, amount):
        if amount <= self.balance + self.overdraft_limit:
            self.balance -= amount
            print(f"Withdrawn: {amount}")
            print(f"New Balance: {self.balance}")
        else:
            print("Overdraft limit exceeded!")


savings = SavingsAccount("Visal", 2000, 5)
current = CurrentAccount("Dara", 2000, 500)


print("Savings Account")
print("Owner:", savings.owner)
print("Balance:", savings.balance)
print(f"Interest Rate: {savings.interest_rate}%")
print("Interest:", savings.calculate_interest())

print()


print("Current Account")
print("Owner:", current.owner)
print("Balance:", current.balance)
print("Overdraft Limit:", current.overdraft_limit)
