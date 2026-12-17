class Solution:
    def solve(self, board: List[List[str]]) -> None:
        
        queue = deque()
        ROWS = len(board)
        COLS = len(board[0])
        DIRECTIONS = [(-1,0), (0,1), (1,0), (0,-1)]
        visited = set()

        for i in range(ROWS):
            if board[i][0] == "O" and (i,0) not in queue:
                queue.append((i,0))
                visited.add((i,0))
            if board[i][COLS-1] == "O" and (i,COLS-1) not in queue:
                queue.append((i,COLS-1))
                visited.add((i,COLS-1))

        for i in range(COLS):
            if board[0][i] == "O" and (0,i) not in queue:
                queue.append((0,i))
                visited.add((0,i))
            if board[ROWS-1][i] == "O" and (ROWS-1,i) not in queue:
                queue.append((ROWS-1,i))
                visited.add((ROWS-1,i))

        def bfs(r,c):
            
            if r < 0 or r >= ROWS or c < 0 or c >= COLS or board[r][c] == "X" or (r,c) in visited:
                return 

            visited.add((r,c))
            queue.append((r,c))

        while queue:

            for i in range(len(queue)):
                r,c = queue.popleft()
                for dr,dc in DIRECTIONS:
                    bfs(r+dr, c+dc)
        
        # print(visited)
        for i in range(ROWS):
            for j in range(COLS):
                if board[i][j] == "O" and (i,j) not in visited:
                    board[i][j] = "X"

        
                