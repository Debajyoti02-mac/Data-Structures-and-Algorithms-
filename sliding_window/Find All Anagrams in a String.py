s = "cbaebabacd"
p = "abc"
k = len(p)

hash1 = {}
result = []

# Calculate pattern frequency once
for char in p:
    hash1[char] = hash1.get(char, 0) + 1

for i in range(len(s) - k + 1):
    window = s[i:i+k]
    hash2 = {}

    # Calculate window frequency
    for char in window:
        hash2[char] = hash2.get(char, 0) + 1

    if hash1 == hash2:
        result.append(i)

print(result)