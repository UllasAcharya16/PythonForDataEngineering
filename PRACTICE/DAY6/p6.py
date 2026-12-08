numbers = [4, 5, 6, 7, 0, 1, 2]
target = 0

s = 0
e = len(numbers) -1

while s <= e:
    mid = s + (e - s)//2
    if numbers[mid] == target:
        print(mid)
        break
    elif numbers[s] <= numbers[mid]:
        if numbers[s] <= target <= numbers[mid]:
            e = mid - 1
         
        else:
            s = mid +1
    else:
        if numbers[mid] <= target <= numbers[e]:
            s = mid + 1
        else:
            e =mid -1
        