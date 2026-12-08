text = "python is easy and python is powerful"

text = text.split(" ")
d = {}

for word in text:
    if word in d:
        d[word] +=1
    else:
        d[word] = 1 
        
print(d)