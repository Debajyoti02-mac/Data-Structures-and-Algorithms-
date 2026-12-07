
nums = [1, 2, 3, 4]

left = 0
prefix = []
product = 1

for i in range(len(nums)):
    prefix.append(product)
    product *= nums[left]
    left += 1

print("Prefix:", prefix)

# Suffix
# so here basically it became like [1,1,1,1]
sufix = [1]*len(nums)
right = len(nums) - 1
product_sufix = 1

for i in range(len(nums)-1,-1,-1): # run loop all over the element 
    sufix[i] = product_sufix # here basically we assign based on the condition like [1,1,1,1] -> [1,1,4,1] -> [1,12,4,1] -> [24,12,4,1]
    product_sufix *= nums[right]
    right -= 1

print("Suffix:", sufix) 

# Final answer
answer = []

for i in range(len(prefix)):
    result = prefix[i] * sufix[i]
    answer.append(result)

print("Answer:", answer)
