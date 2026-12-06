s = "()[]"

# Create a function 
def is_valid(s):
    # create pairs 
    pairs = {
    ')': '(',
    ']': '[',
    '}': '{'
}
    
    # take a stack 
    stack = []
    # node 
    valid = True 
    
    for char in s :
        if char in '([{':
            stack.append(char)
        else:
            # stack [-1] reverse is not in pairs then its not valid 
            if not stack or stack [-1]!=pairs[char]:
                valid=False
                break 
            # when match just pop the pairs one by one 
            stack.pop()
    return valid and not stack 

print(is_valid(s))
        