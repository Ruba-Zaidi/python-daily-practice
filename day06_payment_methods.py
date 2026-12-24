class UpiPayment:
    def __init__(self, amount):
        self.amount = amount

    def pay(self):
        return(f"Paid Rs.{self.amount} using UPI")

class CardPayment:
    def __init__(self, amount):
        self.amount = amount

    def pay(self):
        return(f"Paid Rs.{self.amount} using Card")

class CashPayment:
    def __init__(self, amount):
        self.amount = amount

    def pay(self):
        return(f"Paid Rs.{self.amount} using Cash")

obj = [UpiPayment(1000), CardPayment(2000), CashPayment(3000)]

for p in obj:
    print(p.pay())

