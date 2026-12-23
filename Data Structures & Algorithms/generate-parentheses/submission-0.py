# Time:  O(4^n / sqrt(n)), n = number of bracket pairs
# Space: O(n) recursion depth; the strings held on that path add up to O(n^2)
#        (output list not counted)
#
# Interview note: good to present as optimal in time. For O(n) extra space,
# build in one shared list: append before the recursive call, pop after it,
# and join at the base case.
# Asked at: Google, Microsoft, Amazon, Salesforce, Apple, NVIDIA, Adobe, Uber
#   | Watch: Meta, Flipkart, Intuit, Oracle, ServiceNow
# (my assessment, not a guarantee; company tags are user-reported)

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
        