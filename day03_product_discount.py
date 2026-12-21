class Product:
    discount = 10
    def __init__(self, name, price):
        self.name = name
        self.price = price

    def final_price(self):
        return (self.price - (self.price * Product.discount /100))

    @classmethod 
    def change_discount(cls, new_discount):
        cls.discount = new_discount 

    @staticmethod
    def is_valid_price(price):
        return price > 0

p1 = Product("laptop", 68000)
p2 = Product("Earpods", 2500)

print(p1.final_price())
print(p2.final_price())

Product.change_discount(20)

print(p1.final_price())
print(p2.final_price())

print(Product.is_valid_price(999))
print(Product.is_valid_price(0))