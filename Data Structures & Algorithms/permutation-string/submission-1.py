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