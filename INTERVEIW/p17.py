numbers = [1, 2, 3, 2, 4, 5, 1, 3]

unique = []
dub = []

for num in numbers:
    if num not in unique:
        unique.append(num)
    elif num not in dub :
        dub.append(num)  
        
print(dub)      