words = ["flower", "flow", "flight"]
st = ""

word = words[0]

for ch in range(len(word)):
    found = True
    
    for w in words[1:]:
        if ch >= len(w) or word[ch] != w[ch]:
            found = False
            break 
    
    if found:
        st += word[ch]
    else:
        break   
    
    
print(st)