nums = [4, 5, 6, 7, 0, 1, 2]
target = 0

def search(nums,target):
    left = 0 
    right = len(nums)-1 
    
    while left <= right :
        mid = (left+right)//2 
        if mid == target :
            return nums[mid]
        elif mid > target :
            right = mid - 1 
        else:
            left = mid + 1 
    
print(search(nums,target))