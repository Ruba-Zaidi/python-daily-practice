class Vehicle:
    def __init__(self, brand):
        self.brand = brand
    def show(self):
        return (f"Brand: {self.brand}")
    def start(self):
        return(f"Vehicle is starting")

class Car(Vehicle):
    def __init__(self, brand, model):
        super().__init__(brand)
        self.model = model

    def start(self):
        return(f"{self.brand} is starting")

car = Car("Maruti", "Ciaz")

print(car.show())
print(car.start())

vehicle = Vehicle("Maruti")
print(vehicle.start())