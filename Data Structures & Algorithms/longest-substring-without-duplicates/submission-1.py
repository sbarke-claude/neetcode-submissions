class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:

        hm = {}

        start = 0

        size = 0


        for i in range(len(s)):
            if s[i] not in hm:
                hm[s[i]] = i
            else:
                if hm[s[i]] < start:
                    hm[s[i]] = i
                else:
                    start = hm[s[i]] + 1
                    hm[s[i]] = i
                
            size = max(size, i-start+1)
        
        return size

        