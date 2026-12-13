temperatures = [73, 74, 75, 71, 69, 72, 76, 73]
stack = []
pov = 0 
result = [0]*len(temperatures)
for i in range(len(temperatures)):
    while stack and temperatures[i]>temperatures[stack[-1]]:
        pov = stack.pop()
        result[pov] = i-pov
    stack.append(i) # storeing index in that and useful for next 
    
print(result)
        