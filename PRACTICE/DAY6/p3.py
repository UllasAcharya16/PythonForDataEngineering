numbers = [2, 7, 11, 15, 3, 6]
target = 9

seen = {}

for i , num in enumerate(numbers):
    val = target - num 
    if val in seen:
        print([ seen[val] , i])
    else:
        seen[num] = i
        
