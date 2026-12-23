class Solution:
    def generateParenthesis(self, n: int) -> List[str]:
        result = []

        def backtrack(string, opened, closed):
            if opened==closed==n:
                result.append(string)
                return
            
            if closed<opened:
                backtrack(string + ')', opened, closed + 1)

            if opened < n:
                backtrack(string +  '(', opened + 1, closed)
        
        backtrack("", 0, 0) 
        return result
        