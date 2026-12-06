# Create Object Class 
class Mini_stack:
    def __init__(self):
        self.stack = []
        self.min_stack = [] # it basically not original stack it use to find out the minimum value fromt he stack 
    def push(self,value):
        self.stack.append(value) # push one by one value 
        if not self.min_stack:
            self.min_stack.append(value)
        elif value <=self.min_stack[-1]: # here the logic says that if the current value is lower is same to the minstack then the value can enter
            self.min_stack.append(value)
        return self.min_stack[-1]
    def pop(self):
        if not self.stack:
            return None
        value = self.stack.pop() # remove the last element 
        if value == self.min_stack[-1]: # if the value is the same of the old stack and the min stack then min stack also remove it 
            self.min_stack.pop()
        return value # return the remove value 
    def peak(self):
        return self.stack[-1] # show out the last element enter on the stack 
    def is_empty(self):
        if len(self.stack) != 0 : # check empty or not 
            return False 
        return True
    def get_min(self): # return back the last element stores in the min_stack 
        if not self.min_stack:
            return None
        return self.min_stack[-1]

Stack = Mini_stack()
Stack.push(5)
Stack.push(3)
Stack.push(2)
print(Stack.push(7))
print(Stack.get_min())

        