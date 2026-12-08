sentence = "data engineering is good and data engineering is interesting"

freq = {}
words = sentence.split()

for num in words:
    freq[num] = freq.get(num, 0) + 1
    
MostRepeated= max(freq, key=freq.get)

print(MostRepeated)