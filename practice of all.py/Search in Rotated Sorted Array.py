nums = [4, 5, 6, 7, 0, 1, 2]
target = 0

left = 0
right = len(nums) - 1

while left <= right:
    mid = (left + right) // 2

    if nums[mid] == target:
        print(mid)
        break

    # Left half is sorted
    elif nums[left] <= nums[mid]:

        if nums[left] <= target < nums[mid]:
            right = mid - 1
        else:
            left = mid + 1

    # Right half is sorted
    else:

        if nums[mid] < target <= nums[right]:
            left = mid + 1
        else:
            right = mid - 1

else:
    print(-1)