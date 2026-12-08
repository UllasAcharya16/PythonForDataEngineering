text = "python programming"

vowel = "aeiou"
count = 0

for letter in text:
    if letter in vowel:
        count += 1

print(count)