numbers = [1, 5, 3, 4, 2, 6, 8]
k = 2
seen = set()
result = []

for num in numbers:
    r = num - k
    t = num + k
    if r in seen:
        result.append((r , num))
    
    if t in seen:
        result.append((t , num))
        
    
    seen.add(num)
        

print(result)