nums = [1, 2, 1]
n = len(nums)
stack = []
results = [-1] * n

for i in range(2 * n):
    index = i % n

    while stack and nums[index] > nums[stack[-1]]:
        pos = stack.pop()
        results[pos] = nums[index]

    if i < n:
        stack.append(index)

print(results)