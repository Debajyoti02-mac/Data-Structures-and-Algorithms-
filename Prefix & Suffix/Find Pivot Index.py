nums = [1, 7, 3, 6, 5, 6]

total = sum(nums)
print(f'the total of the list is : {total}') # first calculate the sum of the full list 

left_sum = 0 # assign left sum as a var 

for i in range(len(nums)): # run the loop all over the list 
    right_sum = total-left_sum-nums[i] # calculate the right sum 
    """
    logic behind right sum > 
    24 - 1 - 1 = 22
    24-8-7 = 11
    24-11-3 = 10
    """
    if left_sum == right_sum:
        print(i)
    else: left_sum+=nums[i]