numbers = [12, 5, 8, 12, 20, 8, 15]
first =  float("-inf")
second = float("-inf")

for num in numbers:
    if first < num:
        second = first
        first = num
       
        
    if first > num > second:
        second = num
        
print(second)

