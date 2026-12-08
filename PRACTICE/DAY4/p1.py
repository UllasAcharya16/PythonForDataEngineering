numbers = [0, 1, 0, 3, 12, 0, 5]

l = 0
for r in range(len(numbers)):
    if numbers[r] != 0:
        numbers[l] =  numbers[r]
        l += 1

while l < len(numbers):
    numbers[l] = 0
    l+=1
    
print(numbers)