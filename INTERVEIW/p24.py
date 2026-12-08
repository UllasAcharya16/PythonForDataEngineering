words = ["apple", "ant", "banana", "ball", "cat"]

d = {}

for word in words:
    first_letter = word[0]
    
    if first_letter not in  d:
        d[first_letter] = []
        
    d[first_letter].append(word)
        
print(d)