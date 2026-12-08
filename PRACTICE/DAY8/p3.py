numbers = [4, 5, 6, 5, 4, 3, 5, 6, 6]

freq = {}
res = []

for num in numbers:
    if num in freq:
        freq[num] += 1
    else:
        freq[num] = 1


freq = sorted(freq.items() , key = lambda x: (-x[1] , x[0]))


for num , count in freq:
    for i in range(count):
        res.append(num)
        
print(res)