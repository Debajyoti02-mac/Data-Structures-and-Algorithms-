nums = [0, 1, 0, 3, 12]
pos = 0 
# so use loop over the length 
for i in range(len(nums)):
    if nums[i]!=0 : # check either the element is the zero or not 
        nums[pos] = nums[i] # if not then add the items based on the index
        pos+=1 # implement the pos 
        
for i in range(pos,len(nums)):
    nums[pos]=0
    pos+=1

print(nums)