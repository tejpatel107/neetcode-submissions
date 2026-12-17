class Solution:
    def maxAreaOfIsland(self, grid: List[List[int]]) -> int:
        
        visited = set()

        def dfs(r,c,count):

            if not (0 <= r < len(grid)) or not(0 <= c < len(grid[0])) or grid[r][c] == 0 or (r,c) in visited:
                return 0

            visited.add((r,c))
            return 1 + dfs(r-1,c, count+1) + dfs(r,c+1, count+1) + dfs(r+1,c, count+1) + dfs(r,c-1, count+1)

        maxArea = 0
        for row in range(len(grid)):
            for col in range(len(grid[0])):
                if grid[row][col] == 1 and (row,col) not in visited:
                    maxArea = max(maxArea, dfs(row,col, 0))
        
        return maxArea