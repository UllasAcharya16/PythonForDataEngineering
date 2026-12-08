numbers = [1, 2, 1, 3, 2, 1, 4, 3]

freq= {}

for num in numbers:
    freq[num] = freq.get(num , 0) +1
    
print(freq)