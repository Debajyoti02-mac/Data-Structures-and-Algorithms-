nums = [-5, -2, -8, -1]
left = 0 # just a pointer 
max_sum = nums[0] # to holding the value of max elemnt 
current_sum = 0 # calculate the sum 
while left < len(nums): # run the loop 
    current_sum += nums[left] # calculate sum 
    max_sum = max(max_sum , current_sum) # with this calculate the maximum 
    if current_sum<0: # if the sum is lower than 0 then it will be 0 reset 
        current_sum = 0 
    left+=1 # left always moving 
    
print(max_sum)
    
    
    
