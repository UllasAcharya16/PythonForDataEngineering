students = {
    "Ullas": 85,
    "Rahul": 72,
    "Anu": 91,
    "Raj": 68
}


stu_name = []
for name , mark in students.items():
    if mark > 75:
        stu_name.append(name)
        
print(stu_name)
        