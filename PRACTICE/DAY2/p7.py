students = [
    {"name": "Asha", "marks": 85, "age": 20},
    {"name": "Ravi", "marks": 90, "age": 21},
    {"name": "Kiran", "marks": 85, "age": 19},
    {"name": "Meena", "marks": 90, "age": 20}
]

stu = sorted(students, key=lambda x: (-x["marks"], x["age"]))

print([x["name"] for x in stu])