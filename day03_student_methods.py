class Student:
    sch_name= "ABC School"
    def __init__(self, name, marks):
        self.name = name
        self.marks = marks

    def show(self):
        return(f"{self.name} studies in {Student.sch_name} and scored {self.marks}")

    @classmethod
    def change_school(cls, new_name):
        cls.sch_name = new_name

    @staticmethod
    def is_pass(marks):
        return marks>= 40

student1= Student("Alice", 87)
student2= Student("John", 56)

print(student1.show())
print(student2.show())

Student.change_school("XYZ School")
print(student1.show())
print(student2.show())

print(Student.is_pass(80))
print(Student.is_pass(35))

