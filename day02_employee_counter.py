class Employee:
    count = 0
    def __init__(self, name, salary):
        self.name = name
        self.salary = salary
        Employee.count += 1

    def show(self):
        return(f"{self.name} earns Rs.{self.salary}")

emp1 = Employee("Jack", 12000)
emp2 = Employee("Alexa", 15000)
emp3 = Employee("Charlie", 10000)

print(emp1.show())
print(emp2.show())
print(emp3.show())

print("Total employees:", Employee.count)