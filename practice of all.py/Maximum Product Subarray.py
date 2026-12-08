nums = [2, 3, -2, 4]

curr_max = nums[0] # current maximum value 
curr_min = nums[0] # current minimum value 

max_product = nums[0] # max of all 

for i in range(1,len(nums)):
    num = nums[i] 
    
    if num < 0:
        curr_max, curr_min = curr_min, curr_max
    curr_max = max(num , curr_max*num) # check the max from current element current_max*num 
    curr_min = min(num,curr_min*num) # check the min from curent min or num 
    max_product = max(max_product , curr_max) # calculate the max based on the existing max and current max 
print(max_product)
    
        
    
    
    