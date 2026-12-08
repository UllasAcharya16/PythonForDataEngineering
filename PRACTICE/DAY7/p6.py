numbers = [1, 2, 3, -2, 5, 1]
k = 5

prefix_sum = 0
count = 0
seen = {0: 1}

for num in numbers:
    prefix_sum += num

    diff = prefix_sum - k

    if diff in seen:
        count += seen[diff]

    seen[prefix_sum] = seen.get(prefix_sum, 0) + 1

print(count)