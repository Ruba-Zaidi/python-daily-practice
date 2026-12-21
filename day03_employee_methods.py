class Employee:
    company = "TechCorp"
    def __init__(self, name, salary):
        self.name = name
        self.salary = salary

    def show(self):
        return(f"{self.name} works at {Employee.company} and earns Rs.{self.salary}")

    @classmethod 
    def change_company(cls, new_company):
        cls.company = new_company

    @staticmethod 
    def is_bonus_eligible(salary):
        return salary >= 30000

emp1 = Employee("William", 45000)
emp2 = Employee("Sophia", 28000)

print(emp1.show())
print(emp2.show())

Employee.change_company("DataWorks")

print(emp1.show())
print(emp2.show())

print(Employee.is_bonus_eligible(30000))
print(Employee.is_bonus_eligible(28000))