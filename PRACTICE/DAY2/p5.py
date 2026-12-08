a = {"apple": 3, "banana": 2, "mango": 5}
b = {"banana": 4, "mango": 1, "orange": 6}

d = {}

for item in a:
    if item in b :
        d[item] = a[item] + b[item]
    else:
        d[item] = a[item]

for item in b:
    if item not in d:
        d[item] = b[item]

print(d)


d = a.copy()

for item in b:
    d[item] = d.get(item, 0) + b[item]

print(d)