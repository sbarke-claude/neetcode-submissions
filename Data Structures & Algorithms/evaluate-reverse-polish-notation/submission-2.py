class Solution:
    def parse_token(self, token: str):
        try:
            return int(token)
        except ValueError:
            if token in {"+", "-", "*", "/"}:
                return token


    def evalRPN(self, tokens: List[str]) -> int:

        stack = []
        tokens = [self.parse_token(t) for t in tokens]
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
                stack.append(token)
        
        return stack[-1]
        