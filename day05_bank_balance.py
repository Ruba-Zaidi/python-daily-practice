class BankAccount:
    def __init__(self, owner, balance):
        self.owner = owner
        self.__balance = balance

    def get_balance(self):
        return self.__balance

    def deposit(self, amount):
        if (amount > 0):
            self.__balance += amount
        else:
            print("Invalid amount")

    def withdraw(self, amount):
        if 0 < amount <= self.__balance :
            self.__balance -= amount
        else:
            print("Invalid amount or insufficient balance")

acc = BankAccount("Blair", 3000)
print(acc.get_balance())
acc.deposit(1500)
print(acc.get_balance())
acc.withdraw(1600)
print(acc.get_balance())
acc.withdraw(8000)
print(acc.get_balance())

