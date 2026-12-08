text = "banana"
d = {}



for l in text:
    if l in d:
        d[l] = d[l] + 1
    
    else:
        d[l]  = 1

print(d)
print(sorted(d))
print(sorted(d, key=d.get))
print(sorted(d, key=d.get,reverse =True))