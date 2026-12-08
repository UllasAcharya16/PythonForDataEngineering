# Find duplicates

numbers = [1, 2, 3, 2, 4, 5, 1, 6, 3]
unique = []
d = {}

for num in numbers:
    if num in d:
        d[num] +=1
    else:
        d[num] =1

for num in d.keys():
    if d[num] == 1:
        unique.append(num)
        
print(unique)