numbers = [1, 2, 3, 1, 2, 5, 6, 7, 2]

current = [numbers[0]]
longest = []

for i in range(1,len(numbers)):
    
    if numbers[i]  == numbers[i-1] +1:
        current.append(numbers[i])
        
    else:
        if len(current) > len(longest):
            longest = current
    
        current = [numbers[i]]

if len(longest) < len(current):
    longest = current

print(longest)