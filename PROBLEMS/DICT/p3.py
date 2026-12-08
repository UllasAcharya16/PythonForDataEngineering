marks = {
    "Math": 85,
    "Python": 92,
    "SQL": 88
}

highest = 0

for mark in marks.values():
    print(mark)
    if highest < mark:
        highest = mark


for key in marks.keys():
    print(key)
    

for mark in marks.items():
    print(mark)
    

print(highest)
    