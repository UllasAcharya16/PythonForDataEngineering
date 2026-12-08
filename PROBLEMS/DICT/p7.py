
students = {
    "Ullas": 85,
    "Rahul": 92,
    "Akash": 78,
    "Kiran": 88
}


highest = 0
names = ""

for name,mark in students.items():
    if highest < mark:
        highest = mark
        names = name
        
print(names)

print(highest)