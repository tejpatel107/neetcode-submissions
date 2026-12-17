class Solution:
    def islandsAndTreasure(self, grid: List[List[int]]) -> None:
        
        visited = set()
        queue = deque()
        DIRECTIONS = [(-1,0), (0,1), (1,0), (0,-1)]

        def addRoom(r,c):

            if not (0 <= r < len(grid)) or not(0 <= c < len(grid[0])) or grid[r][c] == -1 or (r,c) in visited:
                return

            visited.add((r,c))
            queue.append((r,c))

        for row in range(len(grid)):
            for col in range(len(grid[0])):
                if grid[row][col] == 0:
                    queue.append((row,col))
                    visited.add((row,col))

        dist = 0      
        while queue:
            
            for i in range(len(queue)):
                r,c = queue.popleft()

                grid[r][c] = dist

                for (row,col) in DIRECTIONS:
                    addRoom(r+row,c+col)
            
            dist +=1
