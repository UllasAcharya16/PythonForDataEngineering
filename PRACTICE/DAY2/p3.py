words = ["apple", "ant", "ball", "bat", "cat", "car"]
d = {}

for word in words:
    first_char = word[0] 
    if first_char not in d:
        d[first_char] = []

    d[first_char].append(word)

print(d)