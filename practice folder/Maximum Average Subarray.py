nums = [1, 12, -5, -6, 50, 3]
k = 4

max_average = 0 
average = 0 
for i in range(len(nums)-k+1):
    cal = 0  
    subarray = nums[i:i+k]
    for i in subarray:
        cal+=i
        
    average = cal/k
    max_average = max(max_average , average)
print(f"the max average along the list is : {max_average}")
        
    