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
