nums = [1, 2, 3, -2, 2]
k = 3
count = 0 
for i in range(len(nums)-k+1):
    sum = 0 
    window = nums[i:k+i]
    for i in window:
        sum+=nums[i]
        if sum == k :
            count+=1
print(count)