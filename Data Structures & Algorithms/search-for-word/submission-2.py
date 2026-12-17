class Solution:
    def exist(self, board: List[List[str]], word: str) -> bool:
        
        path = set()
        def dfs(r, c, i):

            if i == len(word):
                return True

            if (not(0 <= r < len(board)) or 
                not(0 <= c < len(board[0])) or 
                word[i] != board[r][c] or
                (r, c) in path):
                return False
            
            path.add((r, c))
            res = (dfs(r - 1, c, i+1) or 
                   dfs(r, c + 1, i+1) or 
                   dfs(r + 1, c, i+1) or
                   dfs(r, c - 1, i+1))

            path.remove((r, c))
            return res

        for i in range(len(board)):
            for j in range(len(board[0])):
                if dfs(i,j,0):
                    return True

        return False
