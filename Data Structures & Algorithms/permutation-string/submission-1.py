# !!! PRACTISE THIS AGAIN - SOLVED WITH STEP-BY-STEP HINTS !!!
# Redo from a blank editor on 1 Jan 2027 and 8 Jan 2027, no hints.
#
# Time:  O(m + n*k), m = len(s1), n = len(s2), k = distinct letters in s1 (<= 26), so O(m + n)
# Space: O(k), at most 26 letters, so O(1)
#
# Interview note: good to present as optimal. Likely follow-up: avoid all() at
# every step by keeping a count of the letters that are currently at zero.
# Asked at: Google, Microsoft, Amazon, Apple, Adobe, Databricks | Watch: Meta, Oracle, Cisco
# (my assessment, not a guarantee; company tags are user-reported)
class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        hm = {}

        for letter in s1:
            if letter not in hm:
                hm[letter] = 1
            else:
                hm[letter] += 1
        s2n = len(s2)
        s1n = len(s1)
        left, right = 0, 0
        
        while right<s2n:

            if right-left+1 > s1n:
                if s2[left] in hm:
                    hm[s2[left]] += 1
                left+=1

            if s2[right] in hm:
                    hm[s2[right]] -= 1
            if all(count == 0 for count in hm.values()):
                return True
            right+=1

        return False