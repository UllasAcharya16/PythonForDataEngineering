text = "Python is very powerful"
rev = ""
text = text[::-1]

words = text.split()

for word in words:
    rev += word[::-1]+ " "

print(rev)
