nums = [1, 2, 3]
k = 1

left = 0 
right = 0 

count = 0 
max_count = 0 
product = 1 
# lets run while loop over the length 
while right < len(nums) :
    product *=nums[right]
    while product >= k and left <= right :
        product//=nums[left]
        left+=1
    count += right-left+1
    
    max_count = max(max_count , count)
    right+=1
print(count)
