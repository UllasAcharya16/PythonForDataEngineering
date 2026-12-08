numbers = [5, 3, 4, 3, 5, 6, 4]

seen = set()

for num in numbers:
    if num in seen:
        print(num)
        break
    seen.add(num)
    
    
number = [12, 7, 5, 8, 10, 3, 9, 4]

d = {"even" :[] ,
     "odd":[]}

for num in number:
    if num % 2 == 0:
        d["even"].append(num)
    else:
        d["odd"].append(num)
        
print(d)