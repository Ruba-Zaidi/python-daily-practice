class Student:
    def __init__(self, name, marks):
        self.name= name 
        self.marks=marks

    def result(self):
       if self.marks >=40:
           return "Pass"
       else:
           return "Fail"


student1 = Student("Ruba", 80)
student2 = Student("Aman", 35)

# print name, marks, and result for both students
print("Student name:", student1.name, "Marks:", student1.marks, "Result:", student1.result())
print("Student name:", student2.name, "Marks:", student2.marks, "Result:", student2.result())