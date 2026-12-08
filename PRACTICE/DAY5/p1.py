numbers = [4, 4, 2, 2, 2, 7, 9]
freq = {}

for num in numbers:
    freq[num] = freq.get(num, 0) + 1
    
second_largest_key = sorted(freq, key=freq.get)[-2]

print(second_largest_key)