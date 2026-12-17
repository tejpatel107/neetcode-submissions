class Solution:
    def orangesRotting(self, grid: List[List[int]]) -> int:
        
        visited = set()
        queue = deque()
        DIRECTIONS = [(-1,0), (0,1), (1,0), (0,-1)]
        time = 0 

        def addRoom(r,c):

            if not (0 <= r < len(grid)) or not(0 <= c < len(grid[0])) or grid[r][c] == 0 or grid[r][c] == 2 or (r,c) in visited:
                return

            visited.add((r,c))
            queue.append((r,c))

        for row in range(len(grid)):
            for col in range(len(grid[0])):
                if grid[row][col] == 2:
                    queue.append((row,col))
                    visited.add((row,col))

        while queue:
            
            for i in range(len(queue)):
                r,c = queue.popleft()
                for (row,col) in DIRECTIONS:
                    addRoom(r+row,c+col)
            if queue:
                time += 1

        for row in range(len(grid)):
            for col in range(len(grid[0])):
                if grid[row][col] == 1 and (row,col) not in visited:
                    return -1

        return time