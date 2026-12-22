class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def introduce(self):
        return f"I am {self.name} and I am {self.age} years old"

class Student(Person):
    def __init__(self, name, age, marks):
        super().__init__(name, age)
        self.marks = marks

    def result(self):
        return "Pass" if self.marks >= 40 else "Fail"

student = Student("Michael", 30, 75)
print(student.introduce())   # inherited method from Person
print(student.result())      # Student's own method
