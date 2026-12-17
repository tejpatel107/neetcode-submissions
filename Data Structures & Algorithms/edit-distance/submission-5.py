class Solution:
    def minDistance(self, word1: str, word2: str) -> int:
        
        l1 = len(word1)
        l2 = len(word2)

        dp = {}

        def solve(i, j):

            if i == l1:
                return l2 - j
            
            if j == l2:
                return l1 - i
            
            if (i,j) in dp:
                return dp[(i,j)]

            dp[(i,j)] = 0

            if i < l1 and j < l2 and word1[i] == word2[j]:
                dp[(i,j)] += solve(i+1, j+1)
            else:

                insert = 1 + solve(i, j+1)
                delete = 1 + solve(i + 1, j)
                replace = 1 + solve(i + 1, j + 1)

                dp[(i,j)] += min(insert,delete,replace)
            
            return dp[(i,j)]

        return solve(0,0)

                

            