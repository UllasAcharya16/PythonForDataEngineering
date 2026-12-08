data = [[1, 2], [3, 4], [5, 6]]

unique = []

def Flatten(items):
    for item in items:
        if isinstance(item ,list):
            Flatten(item)
        else:
            unique.append(item)

Flatten(data)

print(unique)