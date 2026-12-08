nums = [5, -3, 5]

left = 0
cal = 0
max_count = nums[0]

min_cal = 0
min_count = nums[0]

total = sum(nums)

while left < len(nums):
    num = nums[left]

    # Maximum subarray
    cal += num
    max_count = max(max_count, cal)
    if cal < 0:
        cal = 0

    # Minimum subarray
    min_cal += num
    min_count = min(min_count, min_cal)
    if min_cal > 0:
        min_cal = 0

    left += 1

# Handle all-negative array
if max_count < 0:
    print(max_count)
else:
    circular_max = total - min_count
    print(max(max_count, circular_max))