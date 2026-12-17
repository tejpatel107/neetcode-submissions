class Solution:
    def longestIncreasingPath(self, matrix: List[List[int]]) -> int:
        
        memo = {}

        m = len(matrix)
        n = len(matrix[0])

        def isInBound(i,j):

            if i >= m or i < 0 or j >= n or j < 0:
                return False
            
            return True

        def dfs(i, j, prev, seen):

            if not isInBound(i,j) or matrix[i][j] in seen:
                return 0

            if matrix[i][j] <= prev:
                return 0

            if (i,j) in memo:
                return memo[(i,j)]

            seen.add((i,j))

            up =  dfs(i - 1, j, matrix[i][j], seen)
            right =  dfs(i, j + 1, matrix[i][j], seen)
            down =  dfs(i + 1, j, matrix[i][j], seen)
            left =  dfs(i, j - 1, matrix[i][j], seen)

            res = 1 + max(up, right, down, left)

            memo[(i,j)] = res
            return res

        res = 0
        for i in range(m):
            for j in range(n):
                if (i,j) in memo:
                    res = max(res,memo[(i,j)])
                else:
                    res = max(res,dfs(i,j, -1, set()))
            
        return res


            