#ZEROS TO END

numbers = [0, 1, 0, 3, 12, 0, 5]

# l = 0
# r = len(numbers)-1

# while l < r :
#     if numbers[l] == 0:
#         numbers[l] , numbers[r] = numbers[r], numbers[l]
#     l+=1
#     r-=1
# print(numbers)

pos = 0

for i in range(len(numbers)):
    if numbers[i] != 0:
        numbers[i] , numbers[pos] = numbers[pos] , numbers[i]
        pos +=1
print(numbers)
