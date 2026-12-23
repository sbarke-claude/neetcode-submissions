# Time:  O(n), n = length of s
# Space: O(min(n, k)), k = number of distinct characters
#
# Interview note: optimal, but present submission-2: same idea with less
# repetition (hm[s[i]] = i appears in three branches here).
# Need to practice again to reinforce
# Asked at: Google, Microsoft, LinkedIn, Apple, NVIDIA, Amazon, Atlassian,
#   Adobe, Salesforce, Uber, D. E. Shaw, Rippling | Watch: Meta, IBM, Oracle,
#   Cisco, Palo Alto Networks, ServiceNow, Flipkart
# (my assessment, not a guarantee; company tags are user-reported)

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

        
