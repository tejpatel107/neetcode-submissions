class Solution:
    def minWindow(self, s: str, t: str) -> str:
        
        t_dict = collections.Counter(t)
        tCount = len(t_dict)

        l, r = 0, 0
        currCount = 0
        count = { }
        res, resLen = [0,0], float('inf')

        while r < len(s):
            c = s[r]
            count[c] = count.get(c,0) + 1
            
            if c in t_dict and count[c] == t_dict[c]:
                currCount += 1

            while currCount == tCount:
                if r - l + 1 < resLen: 
                    resLen = r - l + 1
                    res = [l,r]
                
                count[s[l]] -= 1
                if count[s[l]] < t_dict[s[l]]:
                    currCount -= 1
                l += 1

            r += 1

        l, r = res
        return s[l:r+1] if resLen != float('inf') else "" 

