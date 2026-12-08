text = "banana"

d={}

for char in text:
    if char in d.keys():
        d[char] +=1
    else:
        d[char] = 1
        
print(d) 