class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:

        hm = {}

        start,size = 0, 0

        for i in range(len(s)):
            if s[i] in hm:
                if hm[s[i]] >= start:
                    start = hm[s[i]] + 1
            hm[s[i]] = i
                
            size = max(size, i-start+1)
        
        return size