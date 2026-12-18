prices = [100, 80, 60, 70, 60, 75, 85]
result = []

for i in range(len(prices)):
    count = 1
    j = i - 1

    while j >= 0 and prices[j] <= prices[i]:
        count += 1
        j -= 1

    result.append(count)

print(result)