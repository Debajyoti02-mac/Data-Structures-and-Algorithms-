nums = [5, 7, 7, 8, 8, 10]
target = 9

left = 0 
first = 0 
right = len(nums)-1
# for first i jast have to drop one so it should peak the first element position in the list 
while left <= right :
    mid = (left+right)//2
    
    if nums[mid] == target:
        first = mid
        right = mid - 1 
 
    elif nums[mid]>target:
        right = mid-1
    else:
        left = mid+1
        
        
# for last the same just improving one 

last = -1
left = 0 
right = len(nums)-1

while left <= right :
    mid = (left+right)//2
    
    if nums[mid] == target:
        last = mid
        left = mid + 1 
 
    elif nums[mid]>target:
        right = mid-1
    else:
        left = mid+1
        
if first == 0 and last ==-1:
    first = -1 
    last = -1
print([first , last])
        