#SECOND Largest

numbers = [10, 45, 23, 89, 67, 89, 12]

numbers.sort()

lar = numbers[-1]

for i in range(len(numbers)-1, -1,-1):
    if numbers[i] < lar:
        lar = numbers[i]
        break
print(lar)


for i in reversed(numbers):
    print(i)
