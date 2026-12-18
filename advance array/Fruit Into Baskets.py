fruits = [1, 2, 3, 2, 2]
freq = {}

left = 0

for i in fruits:
    if i in freq:
        freq[i] += 1
    else:
        freq[i] = 1

    while len(freq) > 2:
        freq[fruits[left]] -= 1

        if freq[fruits[left]] == 0:
            freq.pop(fruits[left])

        left += 1
print(freq)