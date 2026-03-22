class Employee:
    company="google"
    def __init__(self,name,salary):
        self.name=name
        self.salary=salary
   
    def print_info(self):
        info=f"name is {self.name} and salary is {self.salary}"
        {self.salary}
        return info

    @staticmethod
    def sum(a,b):
        return a+b
   
    @classmethod
    def print_company(cls,new_company):
        cls.company=new_company

    @classmethod
    def change_company(cls,new_company):
        cls.company=new_company

    def salary(self):
        return self.salary
e1=Employee("manish",100000)
e2=Employee("maneesh",200000)
print(e1.company)
print(Employee.company)
e1.print_info()
e2.print_info()
print(e2.sum(5,23))

print(Employee.company)
e1.change_company("Acer")
print(Employee.company)