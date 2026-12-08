#EVEN NUMBER COUNT

numbers = [10, 15, 22, 31, 40, 55, 62]

count = 0

for i in range(len(numbers)):
    if numbers[i] % 2 == 0:
        count +=1
print(count) 