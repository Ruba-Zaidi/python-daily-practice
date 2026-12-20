class Student:
    school_name = "ABC School"
    def __init__(self, name, marks):
        self.name = name
        self.marks = marks

    def show(self):
        return(f"{self.name} studies in {Student.school_name} and scored {self.marks}")

student1 = Student("Alice", 86)
student2 = Student("Ariel", 35)

print(student1.show())
print(student2.show())