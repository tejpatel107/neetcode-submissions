class Solution:
    def numDistinct(self, s: str, t: str) -> int:
    
        m = len(s)
        n = len(t)

        memo = {}

        def solve(i, j, sub):
            
            if j == n:
                return 1
            
            if i == m:
                return 0

            if (i,j) in memo:
                return memo[(i,j)]
            
            memo[(i,j)] = solve(i + 1, j, sub)

            if s[i] == t[j]:

                memo[(i,j)] += solve(i + 1, j + 1, sub + s[i])

            return memo[(i,j)]

        return solve(0, 0, "")