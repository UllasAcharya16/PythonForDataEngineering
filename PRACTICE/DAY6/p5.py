#Kadane's Algo

numbers = [-2, 1, -3, 4, -1, 2, 1, -5, 4]

current = numbers[0]
max_sum = numbers[0]

for num in numbers[1:]:
    current = max(num , current + num)
    
    max_sum = max(max_sum , current)
    
print(max_sum)