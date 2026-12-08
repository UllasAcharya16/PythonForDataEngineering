numbers = [3, 1, 3, 2, 1, 4, 2, 5]

res = []

for num in numbers:
    if num not in res:
        res.append(num)
        
print(res)
