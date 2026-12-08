numbers = [2, 7, 11, 15, 3, 6]
target = 9

result = []
s = set()

for num in numbers:
    t = target - num
    if t in s:
        result.append( (t , num))
    else:
        s.add(num)
        
print(result)