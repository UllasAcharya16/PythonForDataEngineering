numbers = [10, 20, 30, 40, 50]
k = 7
k = k % len(numbers)

numbers.reverse()

numbers[:k] = sorted(numbers[:k])

numbers[k:] = sorted(numbers[k:] )

print(numbers)