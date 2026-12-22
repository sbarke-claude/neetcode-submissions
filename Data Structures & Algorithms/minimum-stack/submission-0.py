# Time:  O(1) for push, pop, top and getMin
# Space: O(n) for the two stacks
#
# Interview note: good to present; this is optimal.
# submission-1 does the same in less code, so prefer that one.
# Asked at: Google, Microsoft, Amazon, NVIDIA, Apple, LinkedIn, Adobe,
#   Salesforce, Uber | Watch: Meta, Flipkart, IBM, Oracle,
#   Palo Alto Networks, Snowflake
# (my assessment, not a guarantee; company tags are user-reported)

class MinStack:

    def __init__(self):
        self.stack = [] 
        self.minStack = []
        

    def push(self, val: int) -> None:
        self.stack.append(val)
        
        if self.minStack:
            self.minStack.append(min(self.minStack[-1], val))
        else:
            self.minStack.append(val)
        

    def pop(self) -> None:
        self.stack.pop()
        self.minStack.pop()
        

    def top(self) -> int:
        return self.stack[-1]

    def getMin(self) -> int:
        return self.minStack[-1]
