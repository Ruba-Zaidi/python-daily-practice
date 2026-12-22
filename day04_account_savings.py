class Account:
    def __init__(self, owner, balance):
        self.owner = owner
        self.balance = balance

    def deposit(self, amount):
       self.balance += amount

    def interest(self):
        return( self.balance * 2 / 100)

    def show(self):
        return(f"{self.owner} has rs.{self.balance}")

class SavingsAcc(Account):
    def __init__(self, owner, balance, ):
        super().__init__(owner, balance)

    def interest(self):
        return(self.balance *5 / 100)

acc = SavingsAcc("Gabby", 2000)
acc.deposit(1000)
print(acc.show())
print(acc.interest())

A = Account("Alice", 3500)
print(A. show())