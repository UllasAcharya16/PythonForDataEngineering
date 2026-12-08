height = [4, 2, 0, 3, 2, 5]

l = 0
r = len(height) - 1

left_max = 0
right_max = 0

water = 0

while l < r:

    if height[l] < height[r]:

        # Find the highest building on left
        if height[l] >= left_max:
            left_max = height[l]

        else:
            # Collect water
            water += left_max - height[l]

        l += 1

    else:

        # Find the highest building on right
        if height[r] >= right_max:
            right_max = height[r]

        else:
            # Collect water
            water += right_max - height[r]

        r -= 1

print(water)