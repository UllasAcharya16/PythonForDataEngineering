
numbers = [2, 3, 1, 2, 4, 3]
k = 7

left  = 0
total = 0
minimum = float("inf")

for right in range(len(numbers)):
    total += numbers[right]
    
    while k <= total:
        minimum = min(minimum , (right - left )+1)
        print(numbers[left:right + 1])
        total -= numbers[left]
        left +=1

print(minimum)