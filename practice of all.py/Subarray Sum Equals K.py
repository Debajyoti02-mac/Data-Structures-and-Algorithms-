nums = [1, 2, 3, 2, 1]
k = 5
count = 1
right = 0 
left = 0 
sum = 0 
while right < len(nums):
    sum += nums[right]
    while sum > k :
        sum-=nums[left]
        left+=1
    if sum==k:
        count+=1
    right+=1
print(count)
        
    
        
