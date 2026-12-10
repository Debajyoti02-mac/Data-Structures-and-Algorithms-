nums = [1, 2, 3, 4]

prefix = []
left = 0 
product = 1

for i in range(len(nums)):
    prefix.append(product)
    product*=nums[left]
    left+=1
print(prefix) # so got an prefix 

# left build the suffix 
# suffix logic was create a empty list and fil the value one by one from right side 
suffix=[1]*len(nums) # so its done 

right = len(nums)-1
product = 1

for i in range(len(nums)-1,-1,-1):
    suffix[i]=product
    product*=nums[right]
    right-=1
print(suffix)

answer = []
for i in range(len(prefix)):
    final = prefix[i]*suffix[i]
    answer.append(final)
print(answer)