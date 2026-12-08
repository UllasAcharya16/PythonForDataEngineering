numbers = [1, 2, 4, 6, 7, 9]

s = set(numbers)

missing =[]

for num in range(min(numbers) , max(numbers) + 1):
    if num not in s:
        missing.append(num)
        
print(missing)
        