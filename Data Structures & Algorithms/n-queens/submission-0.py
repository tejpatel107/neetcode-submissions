class Solution:
    def solveNQueens(self, n: int) -> List[List[str]]:
        
        board = [["." for i in range(n)] for j in range(n)]
        # print(board)
        colSet = set()
        DIRECTIONS = [(-1,-1), (-1,1), (1,1), (1,-1)]

        res = []
        
        def isColumnSafe(col):
            if col in colSet:
                return False
            return True

        def traverseDiagonal(row,col,direction):
            
            if (row >= len(board) or row < 0 or col >= len(board) or col < 0):
                return True
            if board[row][col] == "Q":
                return False

            return traverseDiagonal(row + direction[0],col + direction[1], direction)

        def areDiagonalsSafe(row,col):

            for r,c in DIRECTIONS:
                if not traverseDiagonal(row + r, col + c, (r,c)):
                    return False

            return True

        def isPlacementSafe(row,col):
            
            if isColumnSafe(col) and areDiagonalsSafe(row,col):
                return True

            return False

        def backtrack(rIdx):

            if rIdx == n:
                # print(board)
                ans = []
                for row in board:
                    temp = ""
                    for col in row:
                        temp += col
                    ans.append(temp)
                print(ans)
                res.append(ans.copy())
                return

            for col in range(n):
                if isPlacementSafe(rIdx,col):
                    board[rIdx][col] = "Q"
                    colSet.add(col)
                    backtrack(rIdx+1)
                    colSet.remove(col)
                    board[rIdx][col] = "."

            # return res


        backtrack(0)
        return res
