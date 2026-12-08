
text = "swiss"

for char in text:
    if text.count(char) == 1:
        print(char)
        break

freq = {}

# Step 1: Count each character
for char in text:
    freq[char] = freq.get(char, 0) + 1

# Step 2: Find the first non-repeating character
for char in text:
    if freq[char] == 1:
        print(char)
        break


#second non-repeating character

text = "swiss"

freq = {}

for char in text:
    freq[char] = freq.get(char, 0) + 1

count = 0

for char in text:
    if freq[char] == 1:
        count += 1

        if count == 2:
            print(char)
            break
