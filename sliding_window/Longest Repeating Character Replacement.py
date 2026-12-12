s = "AABABBA"
k = 1

freq = {}
left = 0
max_length = 0

for right in range(len(s)):
    char = s[right]
    freq[char] = freq.get(char, 0) + 1

    window = right - left + 1
    max_freq = max(freq.values())
    result = window - max_freq

    # Shrink the invalid window
    while result > k:
        freq[s[left]] -= 1
        left += 1

        window = right - left + 1
        max_freq = max(freq.values())
        result = window - max_freq

    # Store the longest valid window
    max_length = max(max_length, window)

print(max_length)