numbers = [1, 2, 3, 4, 5, 6, 7, 8]

d = {
    "even" :[],
    "odd" : []
}

for i in numbers:
    if i % 2 == 0:
        d["even"].append(i)
    else:
        d["odd"].append(i)
        
        
print(d)