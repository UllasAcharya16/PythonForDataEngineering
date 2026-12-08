text = "abcabcbb"

left = 0
seen = {}
max_length = 0

for right in range(len(text)):
    char = text[right]
    if char in seen and seen[char] >= left:
        left = seen[char] + 1
    
    seen[char] = right
    
    max_length = max(max_length, right - left + 1)
    
print(max_length)
        