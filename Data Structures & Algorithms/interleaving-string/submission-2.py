class Solution:
    def isInterleave(self, s1: str, s2: str, s3: str) -> bool:
        
        n = len(s1)
        m = len(s2)
        l = len(s3)

        def solve(i,j,k):

            if i == n and j == m and k == l:
                return True
            
            if k == l:
                return False

            res = False
            if i < n and s1[i] == s3[k]:
                res = res or solve(i+1,j,k+1)
            
            if res:
                return res

            if j < m and s2[j] == s3[k]:
                res = res or solve(i,j+1,k+1)

            return res

        return solve(0,0,0)