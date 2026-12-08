text = "Python is a powerful programming language"

words  = text.split()
longest_word = ""

for word in words:
    if len(word) > len(longest_word):
        longest_word = word

print(longest_word)