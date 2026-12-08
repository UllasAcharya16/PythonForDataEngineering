# Parent Class
class Employee:
    def __init__(self, name, salary):
        self.name = name
        self.salary = salary

    def display(self):
        print(f"Name: {self.name}")
        print(f"Salary: ${self.salary:,}")


# Child Class (inherits from Employee)
class Developer(Employee):
    def __init__(self, name, salary, programming_language):
        # 1. Use super() to pass name and salary to the Parent Class constructor
        super().__init__(name, salary)
        
        # 2. Add the unique attribute for the Developer class
        self.programming_language = programming_language

    # Overriding the display method to include the programming language
    def display(self):
        # Call the parent's display method first to print name and salary
        super().display()
        print(f"Language: {self.programming_language}")

# --- Demonstration ---

# 1. Create a regular Employee
emp1 = Employee("Alice", 70000)
print("--- Employee Info ---")
emp1.display()

print("\n" + "="*20 + "\n")

# 2. Create a Developer (notice we pass 3 arguments instead of 2)
dev1 = Developer("Raj", 95000, "Python")
print("--- Developer Info ---")
dev1.display()
