nums = [100, 4, 200, 1, 3, 2]
num = set(nums)
count = 1
longest = 0
for i in num:
    if i-1 not in num:
        count=count
        current = i
        while current+1 in num:
            current+=1
            count+=1
    longest = max(longest, count)
print(longest)
    