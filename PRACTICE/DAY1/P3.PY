numbers = [1, 2, 3, 5, 6]

n = len(numbers) + 1
expected = n * (n + 1) // 2
missing = expected - sum(numbers)

print(missing)