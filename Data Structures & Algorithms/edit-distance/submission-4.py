class Solution:
    def minDistance(self, word1: str, word2: str) -> int:
        
        l1 = len(word1)
        l2 = len(word2)

        def solve(i, j, count):

            if i == l1:
                return count + l2 - j
            
            if j == l2:
                return count + l1 - i
            
            res = 0
            
            if i < l1 and j < l2 and word1[i] == word2[j]:
                res += solve(i+1, j+1, count)
            else:

                insert = solve(i, j+1, count + 1)
                delete = solve(i + 1, j, count + 1)
                replace = solve(i + 1, j + 1, count + 1)

                res += min(insert,delete,replace)
                
            return res

        return solve(0,0, 0)

                

            