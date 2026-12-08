numbers = [[1, 2], [3, 4], [5, 6]]

res =[]

for sublist in numbers:
    for num in sublist:
        res.append(num)
        
print(res)


# Recursion
numbers = [[1, [2, 3]], [4, [5, 6]]]

result = []
def Flatten(items):
    for item in items:
        if isinstance(item , list):
            Flatten(item)
        else:
            result.append(item)

Flatten(numbers)       
print(result)
        

