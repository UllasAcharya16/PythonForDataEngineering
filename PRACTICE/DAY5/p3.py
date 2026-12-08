numbers = [8, 3, 4, 5, 10, 11, 12, 2]

s = set(numbers)
longest = []
for num in s:
    if num -1 not in s:
        current = []
        n = num

        while n in s:
            current.append(n)
            n += 1
        if len(current) > len(longest):
            longest = current
        
print(longest) 