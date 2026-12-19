class BankAccount:
    def __init__(self, owner, balance):
        self.owner = owner
        self.balance = balance

    def deposit(self, amount):
        self.balance += amount
        return f"Deposited {amount}. New balance is {self.balance}"

    def withdraw(self, amount):
        if amount <= self.balance:
            self.balance -= amount
            return f"Withdrew {amount}. New balance is {self.balance}"
        else:
            print("Insufficient balance")

    def show_balance(self):
        return f"Ruba's balance: Rs. {self.balance}"
    
account = BankAccount("Ruba", 1000)
account.deposit(500)
account.withdraw(300)
account.withdraw(2000)
print(account.show_balance())