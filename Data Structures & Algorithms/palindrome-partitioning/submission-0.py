class Solution:
    def partition(self, s: str) -> List[List[str]]:
        
        res = []

        def isPalindrome(string):
            return string == string[::-1]

        def dfs(idx,splits):

            if idx == len(s):
                res.append(splits[:])
                return
                        
            for i in range(idx,len(s)):

                if isPalindrome(s[idx:i+1]):
                    splits.append(s[idx:i+1]) 
                    dfs(i + 1, splits)
                    splits.pop()
                
        dfs(0,[])
        return res