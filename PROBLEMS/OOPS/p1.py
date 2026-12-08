class Employee:
    def __init__(self , name , salary):
        self.name = name
        self.salary = salary
        
    def increase_salary(self ,percent):
        self.salary = round(self.salary * (1 + percent / 100),2)
        
    def display(self):
        print(self.name)
        print(self.salary)
        
user1 = Employee("raj" , 100)
user1.display()

user1.increase_salary(10)
user1.display()