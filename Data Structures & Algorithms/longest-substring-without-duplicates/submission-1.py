class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        
        seen = set()
        maxLen = 0
        res = 0
        
        i = 0
        while i < len(s):
            
            seen.add(s[i])
            maxLen = 1
            j = i + 1
            while j < len(s) and s[j] not in seen:
                seen.add(s[j])
                maxLen += 1
                j += 1
            
            seen.clear()
            res = max(maxLen,res)
            i += 1
        
        return res
                