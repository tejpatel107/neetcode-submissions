class Solution:
    def minDistance(self, word1: str, word2: str) -> int:
        
        m = len(word1)
        n = len(word2)

        dp = {}

        for i in range(m + 1):
            for j in range(n + 1):
                
                if i == 0 or j == 0:
                    dp[(i,j)] = i + j
                elif word1[i-1] == word2[j-1]:
                    dp[(i,j)] = dp[(i-1,j-1)]
                else:
                    dp[(i,j)] = 1 + min(dp[(i-1,j-1)], dp[(i,j-1)], dp[(i-1,j)])
                
        return dp[(m,n)]
 