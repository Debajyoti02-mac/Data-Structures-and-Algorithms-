# Create Object Class 
class Mini_stack:
    def __init__(self):
        self.stack = []
    def push(self,value):
        self.stack.append(value) # push one by one value 
        return self.stack 
    def pop(self):
        if not self.stack:
            return None
        self.stack.pop() # remove the last element 
    def peak(self):
        return self.stack[-1] # show out the last element enter on the stack 
    def is_empty(self):
        if len(self.stack) != 0 : # check empty or not 
            return False 
        return True
            

Stack = Mini_stack()
Stack.push(5)
Stack.push(3)
Stack.push(2)

print(Stack.push(2))

        