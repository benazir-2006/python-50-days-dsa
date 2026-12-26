class BankAccount:
    def __init__(self, balance, pin):
        self.__balance = balance
        self.__pin = pin
    def deposit(self, amount, pin):
        if pin != self.__pin:
            return "wrong pin"
        elif amount <= 0:
            return "invalid amount"
        else:
            self.__balance = self.__balance + amount
            return self.__balance
    def withdraw(self, amount, pin):
        if pin != self.__pin:
            return "wrong pin"
        elif amount <= 0:
            return "invalid amount"
        elif amount > self.__balance:
            return "insufficient balance"
        else:
            self.__balance = self.__balance - amount
            return self.__balance
acc = BankAccount(2000, 8738)
print(acc.deposit(200, 8738))
print(acc.withdraw(100, 8738))


