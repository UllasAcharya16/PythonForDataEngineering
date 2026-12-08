employees = [
    {"id": 1, "name": "Ullas", "salary": 25000},
    {"id": 2, "name": "Rahul", "salary": 40000},
    {"id": 3, "name": "Priya", "salary": 50000}
]

#extract names
names = [emp["name"] for emp in employees]
print("Names:", names)

#filter > 30000
filtered = [emp for emp in employees if emp["salary"] > 30000]
print("Filtered", filtered)