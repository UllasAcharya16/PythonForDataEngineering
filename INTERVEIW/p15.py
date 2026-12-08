numbers = [10, 25, 7, 40, 15]

min = numbers[0]

for num in numbers:
    if min > num:
        min = num
        
print(min)