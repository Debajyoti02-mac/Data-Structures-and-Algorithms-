prices = [7, 1, 5, 3, 6, 4]

# min count as first 
profit = 0 
minimum = float('inf')
max_profit = 0 
for i in range(len(prices)):
    price = prices[i] # so select a veriable that only has to move 
    
    minimum = min(minimum , price) # find out the minimum value along all 
    
    profit = price - minimum # calculate the profit with along all in list 
    
    max_profit = max(max_profit , profit) # max the profit 
    
print(max_profit)



    



        