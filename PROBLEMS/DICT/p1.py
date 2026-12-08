student = {
    "name": "Ullas",
    "age": 20,
    "branch": "CSE"
}

student["city"] = "Mangalore"

student["name"] = "suraj"
print(student)
print(type(student))

print(student["name"])

print(sorted(student , key = student.get, reverse = True))