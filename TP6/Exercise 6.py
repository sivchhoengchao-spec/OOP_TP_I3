class BankCustomer:
    def __init__(self, name,customer_id ,balance):
        self.__name = name
        self.__customer_id = customer_id
        self.__balance = balance

    def get_name(self):
        return self.__name
    
    def get_balance(self):
        return self.__balance
    
    def get_customer_id(self):
        return self.__customer_id

    def deposit(self, amount):
        if amount <= 0:
            print("Deposit amount must be greater than 0.")
            return
        self.__balance += amount
        print(f"{self.__name} deposited {amount}. New balance is {self.__balance}.")

    def withdraw(self, amount):
        if amount <= 0:
            print("Withdrawal amount must be greater than 0.")
            return
        if amount > self.__balance:
            print(f"{self.__name} has insufficient funds for this withdrawal.")
        else:
            self.__balance -= amount
            print(f"{self.__name} withdrew {amount}. New balance is {self.__balance}.")

    def transfer(self, receiver, amount):
        if amount > self.__balance or amount <= 0:
            print(f"{self.__name} has insufficient funds for this transfer.")
        else:
            self.withdraw(amount)
            receiver.deposit(amount)
            print(f"{amount} transferred from {self.__name} to {receiver.get_name()}.")

    def __str__(self):
        return (
            f"Name: {self.__name}\n"
            f"Customer ID: {self.__customer_id}\n"
            f"Balance: ${self.__balance:.2f}"
        )

# Create three customer objects
customer1 = BankCustomer("Dara", "C001", 1000)
customer2 = BankCustomer("Sokha", "C002", 500)
customer3 = BankCustomer("Vanna", "C003", 800)



print("=== DEPOSIT ===")
customer1.deposit(500)


print("\n=== WITHDRAW ===")
customer2.withdraw(200)


print("\n=== TRANSFER ===")
customer1.transfer(customer2, 300)

print(customer1)