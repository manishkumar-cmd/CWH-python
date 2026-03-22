class Employee:
    def __init__(self,name,salary):
        self.name=name
        self.salary=salary
        print("employee created")
emp1=Employee("manish",50000)
emp2=Employee("rohan",60000)
print(emp1.name)
print(emp1.salary)
print(emp2.name)
print(emp2.salary)

print(dir(emp1))
