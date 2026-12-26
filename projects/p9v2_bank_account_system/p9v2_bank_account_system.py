class BankAccountV2:
    def __init__(self, owner, pin, balance=0):
        self.owner = owner
        self.__pin = pin
        self.__balance = balance if balance >= 0 else 0
        self.history = [f"Account opened with balance {self.__balance}"]
    def verify_pin(self, pin):
        return pin == self.__pin
    def change_pin(self, old_pin, new_pin):
        if old_pin != self.__pin:
            return "wrong old pin"
        if new_pin == self.__pin:
            return "same pin"
        self.__pin = new_pin
        self.history.append("PIN updated")
        return "pin updated"
    def deposit(self, amount, pin):
        if not self.verify_pin(pin):
            return "wrong pin"
        if amount <= 0:
            return "invalid amount"
        self.__balance += amount
        self.history.append(f"Deposited {amount}")
        return f"New balance: {self.__balance}"
    def withdraw(self, amount, pin):
        if not self.verify_pin(pin):
            return "wrong pin"
        if amount <= 0:
            return "invalid amount"
        if amount > self.__balance:
            return "insufficient balance"
        self.__balance -= amount
        self.history.append(f"Withdrew {amount}")
        return f"New balance: {self.__balance}"
    def get_balance(self, pin):
        if not self.verify_pin(pin):
            return "wrong pin"
        return f"Balance: {self.__balance}"
    def show_history(self, pin):
        if not self.verify_pin(pin):
            return "wrong pin"
        return self.history
name = input("Enter owner name: ")
pin = int(input("Set 4-digit PIN: "))
bal = float(input("Enter opening balance: "))
acc = BankAccountV2(name, pin, bal)
while True:
    print("\n1. Deposit  2. Withdraw  3. Balance  4. Change PIN  5. History  6. Exit")
    choice = input("Choose option (1-6): ")
    if choice == "1":
        amt = float(input("Amount to deposit: "))
        p = int(input("Enter PIN: "))
        print(acc.deposit(amt, p))
    elif choice == "2":
        amt = float(input("Amount to withdraw: "))
        p = int(input("Enter PIN: "))
        print(acc.withdraw(amt, p))
    elif choice == "3":
        p = int(input("Enter PIN: "))
        print(acc.get_balance(p))
    elif choice == "4":
        old_p = int(input("Enter old PIN: "))
        new_p = int(input("Enter new PIN: "))
        print(acc.change_pin(old_p, new_p))
    elif choice == "5":
        p = int(input("Enter PIN: "))
        res = acc.show_history(p)
        if isinstance(res, list):
            for item in res:
                print("-", item)
        else:
            print(res)
    elif choice == "6":
        print("Thank you!")
        break
    else:
        print("Invalid choice")
