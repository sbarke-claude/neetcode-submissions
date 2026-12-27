# !!! PRACTISE THIS AGAIN - NOT YET SOLVED ALONE !!!
# The last step (counting s[r] only when r moves) was given to me.
# Redo from a blank editor on 30 Dec 2026 and 6 Jan 2027, no hints.
#
# Time:  O(n), n = length of s (max() looks at no more than 26 counts)
# Space: O(1), at most 26 letters in the map
#
# Interview note: good to present as optimal. Cleaner to explain: a for loop
# that counts s[r] once, then a while loop that shrinks from the left. Same
# O(n), and no r < n edge check.
# Asked at: Google, Microsoft, Amazon, D. E. Shaw, Adobe, Uber
#   | Watch: Meta, ServiceNow
# (my assessment, not a guarantee; company tags are user-reported)

class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        
        hm = {}
        n = len(s)
        l,r = 0,0
        res = 0
        hm[s[0]] = 1
        while(r<n):

            if ((r-l+1)-max(hm.values()))<=k:
                res = max(res, (r-l+1))
                r+=1
                if r<n:
                    if s[r] in hm:
                        hm[s[r]] += 1
                    else:
                        hm[s[r]] = 1
            else:
                hm[s[l]] -= 1
                l+=1

        return res
