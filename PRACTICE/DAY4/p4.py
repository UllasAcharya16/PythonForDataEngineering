numbers = [1, 2, 3, 1, 1, 1, 1]
k = 4
result = []
current = []

for i in range(1,len(numbers)):
    current = []
    total = 0
    
    for j in range(i,len(numbers)):
        current.append(numbers[j])
        total = total + numbers[j]
    
        if total == k:
            if len(result) < len(current):
                result = current.copy()
                
print(result)
        
    