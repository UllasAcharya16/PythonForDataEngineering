text = "aabbvheerrvogmlqcddee"

d = {}



for l in text:
    if l in d:
        d[l] = d[l] + 1
    
    else:
        d[l]  = 1


for char in text:
    if d[char] == 1:
        print(char)
