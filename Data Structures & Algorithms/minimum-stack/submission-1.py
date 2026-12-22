# Time:  O(1) for push, pop, top and getMin
# Space: O(n) for the two stacks
#
# Interview note: good to present; prefer this one over submission-0.
# Likely follow-up: use less extra space (push to minStack only when
# val <= current min). The worst case is still O(n).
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
        
        self.minStack.append(min(val, self.minStack[-1] if self.minStack else val))
        

    def pop(self) -> None:
        self.stack.pop()
        self.minStack.pop()
        

    def top(self) -> int:
        return self.stack[-1]

    def getMin(self) -> int:
        return self.minStack[-1]
