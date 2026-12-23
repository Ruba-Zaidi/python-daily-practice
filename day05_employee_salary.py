class Employee:
    def __init__(self, name, department, salary):
        self.name = name
        self._department = department
        self.__salary = salary

    def get_salary(self):
        return self.__salary
    def set_salary(self, salary):
        if salary > 0:
            self.__salary = salary
        else:
            print("Invalid salary")

emp = Employee("Alex", "Computer Science", 65000)

print(emp.name)
print(emp._department)
print(emp.get_salary())
emp.set_salary(-20000)
print(emp.get_salary())
