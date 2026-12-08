students = [
    ("Ullas", 85),
    ("Rahul", 72),
    ("Anu", 91),
    ("Raj", 80)
]

result=sorted(students , key=lambda x:x[1])

print(result)