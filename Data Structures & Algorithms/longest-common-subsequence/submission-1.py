class Solution:
    def longestCommonSubsequence(self, text1: str, text2: str) -> int:
        
        n = len(text1)
        m = len(text2)

        memo = {}

        def solve(i,j):

            if i > n - 1 or j > m - 1:
                return 0

            if (i,j) in memo:
                return memo[i,j]
        
            if text1[i] == text2[j]:
                memo[i,j] = 1 + solve(i+1,j+1)
            else:
                memo[i,j] = max(solve(i,j+1), solve(i+1,j))
            
            return memo[i,j]

        return solve(0,0)