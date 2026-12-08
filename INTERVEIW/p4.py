# Group numbers
numbers = [1, 2, 3, 4, 5, 6, 7, 8]

d ={"even" : [] ,
    "odd" : []}

for num in numbers:
    if num % 2 == 0:
        d["even"].append(num)
    else:
        d["odd"].append(num)
        
print(d)