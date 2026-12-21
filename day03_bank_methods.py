class BankAccount:
    interest_rate= 5
    def __init__(self, owner, balance):
        self.owner = owner
        self.balance = balance

    def calculate_interest(self):
        return(self.balance * BankAccount.interest_rate / 100)

    @classmethod
    def change_interest(cls, new_rate):
        cls.interest_rate = new_rate

    @staticmethod 
    def is_valid_amount(amount):
        return amount > 0

acc1 = BankAccount("Sofia", 4000)
acc2  = BankAccount("Liam", 2500)

print(acc1.calculate_interest())
print(acc2.calculate_interest())

BankAccount.change_interest(6)
print(acc1.calculate_interest())
print(acc2.calculate_interest())

print(BankAccount.is_valid_amount(500))
print(BankAccount.is_valid_amount(-100))