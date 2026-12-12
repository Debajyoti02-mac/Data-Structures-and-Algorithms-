temperatures = [73, 74, 75, 71, 69, 72, 76, 73]
stack = [] # take a empty stack 
pov = 0 
results = [0]*len(temperatures) # basically it creates a demo same length list like temperature 
for i in range(len(temperatures)):

    while stack and temperatures[i]>temperatures[stack[-1]]: # check the stack index and also the previous value is lower that now value .
        pov = stack.pop() # pop from the last 
        results[pov]=i-pov # then pov index in result and assign their the index of the current index - what pov saved 
        
    stack.append(i)
    
print(results)