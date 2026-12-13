nums = [2, 3, 1, 2, 4, 3]
target = 7

right = 0 
left = 0 
sum = 0 
min_count = float('inf')
while right < len(nums):
    sum+=nums[right]
    
    while sum >= target :
        min_count = min(min_count,right-left+1)
        sum-=nums[left]
        left+=1
    right+=1
print(min_count)
    