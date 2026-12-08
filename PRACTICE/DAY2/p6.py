a = [1, 2, 3, 4, 5, 5]
b = [3, 4, 6]

c =[]

for num in a:
    if num not in b:
        c.append(num)
        
print(c)