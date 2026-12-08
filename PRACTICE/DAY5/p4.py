numbers = [1, 2, 3, 4]
# total = 1
# res = []
# for num in numbers:
#     total = num * total

# for i in range (len(numbers)):
#     res.append(total // numbers[i])
    
# print(res)

res = [1] * len(numbers)

prefix = 1

for i in range(len(numbers)):
    res[i] = prefix
    prefix = numbers[i] * prefix #previous ans * new number = result

suffix = 1
for i in range(len(numbers) - 1, -1, -1):
    res[i] *= suffix
    suffix *= numbers[i]
    
print(res)