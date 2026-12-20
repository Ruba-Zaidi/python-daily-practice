class Car:
    wheels = 4
    def __init__(self, brand, model):
        self.brand = brand
        self.model = model

    def show(self):
        return(f"{self.brand} {self.model} has {self.wheels} wheels")

car1 = Car("toyota", "Corolla")
car2 = Car("Maruti", "Ciaz")

print(car1.show())
print(car2.show())

car1.wheels = 3

print(car1.show())
print(car2.show())