# class Student:
#     def __init__ (self , name , marks):
#         self.name = name
#         self.marks = marks
        
#     def display(self):
#         print("Name:", self.name)
#         print("Marks:", self.marks)
        
#     def is_passed(self):
#         return self.marks >= 40

# s = Student("Ullas", 75)

# s.display()
# print(s.is_passed())

class User:
    def __init__(self, username, role="Standard Member"):
        self.username = username
        self.role = role
        
    def display(self):
        print("Name:", self.username)
        print("Marks:", self.role)

user1 = User("Alice")               # Uses the default role
user2 = User("Bob", "Admin") 

user1.display()
user2.display()
# Overwrites the default role
