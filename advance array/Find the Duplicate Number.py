nums = [1, 3, 4, 2, 2] 
element = 0 
seen = []

for i in range(len(nums)):
    if nums[i] in seen :
        element = nums[i]
    seen.append(nums[i])
print(element)
    