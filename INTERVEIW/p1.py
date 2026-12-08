# Count frequency using a dictionary

numbers = [1, 2, 2, 3, 1, 4, 2, 3]

d ={}
for num in numbers:
    if num in d:
        d[num] +=1
    else:
        d[num] =1
        
print(d)