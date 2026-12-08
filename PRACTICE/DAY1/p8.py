words = ["apple", "banana", "apple", "orange", "banana", "grapes"]

d ={}

for fruit in words:
    if fruit in d:
        d[fruit] = d[fruit] + 1
    else:
        d[fruit] = 1
        
result = []

for fruit , count in d.items():
    if count == 1:
        result.append(fruit)
        
print(result)