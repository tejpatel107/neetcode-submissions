class Solution:
    def numDecodings(self, s: str) -> int:
        
        if len(s) == 1 and s[0] != "0":
            return 1
        elif len(s) == 1 and s[0] == "0":
            return 0

        memoize = {}

        def count(idx):

            if idx >= len(s):  
                return 1

            if s[idx] == "0":
                return 0

            if idx == len(s) -1 and s[idx] != '0':
                return 1

            result = count(idx+1)
            if (s[idx] == '1' or (s[idx] == '2' and idx+1 < len(s) and s[idx+1] <= '6')):
                result += count(idx+2)
            
            memoize[s[idx:]] = result
            return memoize[s[idx:]]

        return count(0)