class Student:

    def __init__(self,name,marks):
        self.name = name
        self.__marks = marks
    
    def get_marks(self):
        return self.__marks

    def set_marks(self,new_marks):
        if 0 <= new_marks <= 100:
            self.__marks = new_marks
            print("Marks Updated")
        else:
            print("Invalid marks.")
    
    def get_status(self):
        if self.__marks >= 50:
            return "pass"
        return "fail"

student = Student("Amar", 45)
print("Student Name: ", student.name)
print("Student Marks: ", student.get_marks())
print("Student Status: ", student.get_status())

student.set_marks(66)
print("Student Marks: ", student.get_marks())
student.set_marks(-100)
print("Student Marks: ", student.get_marks())
print("Student status: ", student.get_status())
