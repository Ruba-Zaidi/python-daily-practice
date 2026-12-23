class Product:
    def __init__(self, name, price):
        self.name = name
        self.__price = price

    @property
    def price(self):
        return self.__price

    @price.setter
    def price(self, value):
        if value > 0 :
            self.__price = value
        else:
            print("Invalid Price")

p = Product("TV", 45000)
print(p.name)
print(p.price)
p.price = 50000
print(p.price)
p.price = -20
print(p.price)