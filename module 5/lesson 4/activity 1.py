class Student:

    #class variable
    school = "Codinzy Academy"
    student_count = 0

    def __init__(self,name,grade):
        self.name = name
        self.grade = grade #instance value
        Student.student_count += 1
    
    def show(self):
        print(f"{self.name} (grade - {self.grade}) - {Student.school}")

s1 = Student("Safrin", 9)
s2 = Student("Rajveer", 5)
s3 = Student("Maliha", 8)
s4 = Student("Taharat", 9)

for s in [s1,s2,s3,s4]:
    s.show()

print(f"Total Student Count: {Student.student_count}")