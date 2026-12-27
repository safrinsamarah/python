class Employee:

    company = "TechNova"
    next_id = 1

    def __init__(self,name,department):
        self.name = name
        self.department = department
        self.employee_id = f"Emp - {Employee.next_id:03d}" #id 1 - 001
        Employee.next_id += 1
    
    def show(self):
        print(f"{self.employee_id} | {self.name} | {self.department} | {Employee.company}")

staff = [Employee("Amar", "IT"), Employee("Maliha", "HR"), Employee("Sharif", "Marketing"), Employee("Mahir", "Marketing")]
for e in staff:
    e.show()

print()
print("-----The Company changes its name------")
Employee.company = "TechNova Inc."
for e in staff:
    e.show()