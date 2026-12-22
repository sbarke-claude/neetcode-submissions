# Time:  O(n), n = number of tokens (one pass to parse, one to evaluate)
# Space: O(n) for the parsed list and the stack
#
# Interview note: optimal complexity, but present submission-3 instead.
# Using exceptions to tell operators from numbers, plus an extra parsing
# pass, adds code an interviewer is likely to question.
# Asked at: Google, Amazon, Microsoft, Apple, LinkedIn | Watch: Meta, Oracle
# (my assessment, not a guarantee; company tags are user-reported)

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
        
