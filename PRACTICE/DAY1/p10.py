numbers = [1, 1, 1, 2, 2, 3, 3, 3, 3, 4, 4]

d ={}

for num in numbers:
    if num in d:
        d[num] = d[num] + 1
    else:
        d[num] = 1
        
result = sorted(d , key = d.get , reverse = True)

print(result[:2])