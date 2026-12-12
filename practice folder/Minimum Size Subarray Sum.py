nums = [2, 3, 1, 2, 4, 3]
target = 7

left = 0 
right = 0 
get = 0 
minimum_length = float('inf')
length = 0 
while right < len(nums):
    get+=nums[right]
    
    while get >= target :
        length = right-left+1 
        if minimum_length > length :
            minimum_length = length
        get-=nums[left]
        left+=1
    right+=1
print(0 if minimum_length == float('inf') else minimum_length)