text = "aaabbccccdde"

d = {}

for ch in text:
    if ch in d:
        d[ch] += 1
    else:
        d[ch] = 1

max_char = max(d, key=d.get)

print(max_char )
print(d[max_char])

#Solution 2
text = "aaabbccccdde"

max_count = 0
count = 1
max_char = text[0]

for i in range(1, len(text)):
    if text[i] == text[i - 1]:
        count += 1
    else:
        count = 1

    if count > max_count:
        max_count = count
        max_char = text[i]

print(max_char )
print(max_count)