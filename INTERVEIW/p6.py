# Reverse each word

text = "python is easy"

words = text.split(" ")
rev = ""

for word in words:
    rev =rev + word[::-1] + " "
    
print(rev)
    
