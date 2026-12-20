class BankAccount:
    interest_rate = 5
    def __init__(self, owner, balance):
        self.owner = owner
        self.balance = balance

    def calc_interest(self):
        return self.balance * BankAccount.interest_rate / 100

acc1 = BankAccount("Alice", 20000)
acc2 = BankAccount("Jeorge", 15000)

print(acc1.owner, "Interest:", acc1.calc_interest())
print(acc2.owner, "Interest:", acc2.calc_interest())

BankAccount.interest_rate = 6

print(acc1.owner, "Interest:", acc1.calc_interest())
print(acc2.owner, "Interest:", acc2.calc_interest())