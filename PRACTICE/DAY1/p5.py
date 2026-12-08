a = {"apple": 10, "banana": 20, "orange": 5}
b = {"banana": 15, "orange": 10, "grapes": 8}

c = {}

for fruit , count in a.items():
    if fruit not in b:
        c[fruit] = count

    else:
        c[fruit] = a[fruit] + b[fruit]
    
for fruit , count in b.items():
    if fruit not in c:
        c[fruit] = count
        
print(c)

#Another Solution

a = {"apple": 10, "banana": 20, "orange": 5}
b = {"banana": 15, "orange": 10, "grapes": 8}

c = a.copy()

for fruit, count in b.items():
    c[fruit] = c.get(fruit, 0) + count

print(c)