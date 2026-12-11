nums = [1, 1, 2, 2, 3, 4, 4]
pos = 0

# so basically i do like run loop over the numbers
for i in range(len(nums)):
    # then check is it same with previous element or now 
    if nums[i]!=nums[i-1]:
        # if its true then assign the list position to the value 
        nums[pos]=nums[i]
        pos+=1 # implement the position 
print(nums[:pos])