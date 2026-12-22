# Time:  O(n), n = number of tokens
# Space: O(n) for the stack
#
# Interview note: good to present; this is the optimal approach.
# Tidier: pop once with  b, a = stack.pop(), stack.pop()  then use if/elif.
# Be ready to explain int(a / b): it truncates toward zero, // does not.
# Asked at: Google, Amazon, Microsoft, Apple, LinkedIn | Watch: Meta, Oracle
# (my assessment, not a guarantee; company tags are user-reported)

class Solution:

    def evalRPN(self, tokens: List[str]) -> int:

        stack = []
        for token in tokens:

            if token in {"+", "-", "*", "/"}:
                if token == "+":
                    new_token = stack[-2] + stack[-1]
                if token == "-":
                    new_token = stack[-2] - stack[-1]
                if token == "*":
                    new_token = stack[-2] * stack[-1]
                if token == "/":
                    new_token = int(stack[-2] / stack[-1])

                stack.pop()
                stack.pop()
                stack.append(new_token)
            else:
                stack.append(int(token))
        
        return stack[-1]
        
