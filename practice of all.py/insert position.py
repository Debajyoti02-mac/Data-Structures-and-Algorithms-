nums = [1, 3, 5, 6]
target = 2

# took two pointer 
left = 0 
right = len(nums)-1 

# store node 
get_index = -1 
while left <= right :
    mid = (left+right)//2  # get mid bec it mostly help in binary search 
    # logic : if target match then break and move out the index 
    if nums[mid]==target :
        get_index = mid 
        break 
    # if target is high then move the left to up 
    elif nums[mid]<target :
        left = mid + 1 
        # if target in low then adjust the right to get back 
    else:
        right = mid - 1 
    
    # it cant find the element then return back to left bec left in the one pointer who get adjusted when it is about target is high 
if get_index == -1 :
    get_index = left 
    
print(get_index)
    
    
'''
Why?
- If the target is larger, left moves forward.
- If the target is smaller, right moves backward.
- When the loop ends, left points to the correct insertion position.

'''
