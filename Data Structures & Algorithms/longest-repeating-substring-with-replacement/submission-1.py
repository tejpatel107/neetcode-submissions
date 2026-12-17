class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        
        if len(s) == 1: 
            return s

        l = 0
        r = 0
        res = 0
        count = {}

        while r < len(s):

            count[s[r]] = count.get(s[r],0) + 1

            while l < r and k < (r - l + 1) - max(count.values()):
                count[s[l]] -= 1
                l += 1
            
            res = max(res, r - l + 1)
            r += 1

        return res
