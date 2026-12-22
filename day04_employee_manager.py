class Employee:
    def __init__(self, name, salary):
        self.name = name
        self.salary = salary

    def show(self):
        return (f"{self.name} earns rs.{self.salary}")

class Manager(Employee):
    def __init__(self, name, salary, team_size):
        super().__init__(name, salary)
        self.team_size = team_size

    def bonus(self):
        return self.salary * 10 / 100

manager = Manager("John", 50000, 7)
print(manager.show()) 
print(f"Team size: {manager.team_size}")  
print(manager.bonus())