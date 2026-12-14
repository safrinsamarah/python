class Student:
    def __init__(self, name, student_id):
        self.name = name
        self.student_id = student_id
        self.grades = []
    
    def add_grade(self, marks):
        self.grades.append(marks)
        print(f"Grade {marks} added for {self.name}")
    
    def avg(self):
        if len(self.grades): 0
        return 0
        return round(sum(self.grades)/len(self.grades), 1)

    def show_profile(self):
        print(f"Name: {self.name} | ID: {self.student_id}")
        print(f"Grades: {self.grades} | Average: {self.avg()}")

amy = Student("Amy leen", "103")
Yoona = Student("Min Yoona", "122")

amy.add_grade(88)
amy.add_grade(98)
amy.add_grade(78)
print()
Yoona.add_grade(79)
Yoona.add_grade(80)
Yoona.add_grade(99)
print()
amy.show_profile()
Yoona.show_profile()