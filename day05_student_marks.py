class Student:
    def __init__(self, name, marks):
        self.name = name
        self.__marks = marks

    def get_marks(self):
        return self.__marks

    def set_marks(self, marks):
        if 0 <= marks <= 100:
            self.__marks = marks
        else:
            print("Invalid Marks")

student = Student("Franklin", 81)
print(student.name)
print(student.get_marks())
student.set_marks(-20)
print(student.get_marks())
student.set_marks(80)
print(student.get_marks())