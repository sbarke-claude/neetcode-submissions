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
        