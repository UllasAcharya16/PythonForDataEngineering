a = "listen"
b = "silnt"

anagram = True

for char in a:
    if char not in b:
        anagram = False
        break

if anagram == True:
    print("Anagram")
else:
    print("Not Anagram")