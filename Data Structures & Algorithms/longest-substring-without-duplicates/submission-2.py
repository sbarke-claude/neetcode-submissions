# Time:  O(n), n = length of s
# Space: O(min(n, k)), k = number of distinct characters
#
# Interview note: good to present; optimal. Small tidy-up: merge the two ifs
# into  if s[i] in hm and hm[s[i]] >= start:
# Need to practice again to reinforce
# Asked at: Google, Microsoft, LinkedIn, Apple, NVIDIA, Amazon, Atlassian,
#   Adobe, Salesforce, Uber, D. E. Shaw, Rippling | Watch: Meta, IBM, Oracle,
#   Cisco, Palo Alto Networks, ServiceNow, Flipkart
# (my assessment, not a guarantee; company tags are user-reported)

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
