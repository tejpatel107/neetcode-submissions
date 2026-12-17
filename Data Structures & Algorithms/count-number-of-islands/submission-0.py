class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        
        visited = set()

        def dfs(r,c):

            if not (0 <= r < len(grid)) or not(0 <= c < len(grid[0])) or grid[r][c] == "0" or (r,c) in visited:
                return

            visited.add((r,c))
            dfs(r-1,c)
            dfs(r,c+1)
            dfs(r+1,c)
            dfs(r,c-1)

        islands = 0
        for row in range(len(grid)):
            for col in range(len(grid[0])):
                if grid[row][col] == "1" and (row,col) not in visited:
                    dfs(row,col)
                    islands += 1
        
        return islands