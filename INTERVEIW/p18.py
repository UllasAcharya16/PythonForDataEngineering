numbers = [10, 20, 5, 20, 15, 8]
first = float('-inf')
sec = float('-inf')

for num in numbers:
    if num > first:
        sec = first
        first = num
    
    if first > num > sec:
        sec = num
        
print(sec)