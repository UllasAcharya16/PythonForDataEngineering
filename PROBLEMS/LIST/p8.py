numbers = [10, 15, 22, 33, 40, 51, 62]

even = []
odd = []

for number in numbers:
    if number % 2 == 0:
        even.append(number)
    else:
        odd.append(number)

print(even)
print(odd)