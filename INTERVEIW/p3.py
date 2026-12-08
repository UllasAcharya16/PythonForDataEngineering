# Find the second-largest number

numbers = [50, 45, 30, 22, 12]

high = 0
sec = 0

for num in numbers:
    if num > high:
        sec = high
        high = num
    if sec < num < high:
        sec = num

print(sec)