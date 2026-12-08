
import string

text = "Python @ #is e%asy, and Python is powerful."

text = text.lower()

for char in string.punctuation:
    text = text.replace(char, "")

words = text.split()

frequency = {}

for word in words:
    if word in frequency:
        frequency[word] += 1
    else:
        frequency[word] = 1

print(frequency)
