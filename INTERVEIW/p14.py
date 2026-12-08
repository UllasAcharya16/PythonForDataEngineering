numbers = (10, 45, 23, 67, 12)
max = numbers[0]

for num in numbers:
    if max < num:
        max = num
        
print(max)