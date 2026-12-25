class BankAccount:
    def __init__(self, owner, balance=0):
        self.owner = owner
        self.balance = balance
    def deposit(self, amount):
        if amount <= 0:
            print("Invalid deposit amount")
            return
        self.balance += amount
        print(f"Deposited {amount}. Balance: {self.balance}")
    def withdraw(self, amount):
        if amount <= 0:
            print("Invalid withdrawal amount")
            return
        if amount > self.balance:
            print("Insufficient balance")
            return
        self.balance -= amount
        print(f"Withdrawn {amount}. Balance: {self.balance}")
    def check_balance(self):
        print(f"Owner: {self.owner} | Balance: {self.balance}")
owner = input("Enter owner name: ")
balance = float(input("Enter opening balance: "))
acc = BankAccount(owner, balance)
acc.check_balance()
acc.deposit(float(input("Enter deposit amount: ")))
acc.withdraw(float(input("Enter withdraw amount: ")))
acc.check_balance()
