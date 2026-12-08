numbers = [0, 1, 0, 3, 12, 0, 5]

l = 0

for r in range(len(numbers)):
    if numbers[r] != 0:
        numbers[l] = numbers[r]
        l+=1

while l < len(numbers):
    numbers[l] = 0
    l += 1
    
print(numbers)
        
        
  #WHILE AND POINTER      
        
arr = [0, 1, 0, 3, 12,5,0]

i = 0
j = 0

while j < len(arr):
    if arr[j] != 0:
        arr[i], arr[j] = arr[j], arr[i]
        i += 1
    j += 1

print(arr)