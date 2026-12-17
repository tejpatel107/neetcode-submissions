class TrieNode:
    
    def __init__(self):
        self.children = {}
        self.isEndOfWord = False

class PrefixTree:

    def __init__(self):
        self.root = TrieNode()

    def insert(self, word: str) -> None:
        curr = self.root
        
        for c in word:
            if c not in curr.children:
                curr.children[c] = TrieNode()
            curr = curr.children[c]
        
        curr.isEndOfWord = True

    def search(self, word: str) -> bool:
        curr = self.root

        for c in word:
            if c not in curr.children:
                return False
            curr = curr.children[c]
        return curr.isEndOfWord

    def startsWith(self, prefix: str) -> bool:
        curr = self.root

        for c in prefix:
            if c not in curr.children:
                return False
            curr = curr.children[c]
        
        return True

class Solution:

    def __init__(self):
        self.wordDict = PrefixTree()

    def findWords(self, board: List[List[str]], words: List[str]) -> List[str]:
        
        for word in words:
            self.wordDict.insert(word)
        
        res = set()
        path = set()
        def dfs(string, row, col):
            
            if row < 0 or row >= len(board) or col < 0 or col >= len(board[0]) or (row,col) in path:
                return 

            path.add((row,col))
            string += board[row][col]
            
            if self.wordDict.search(string): 
                res.add(string)
                dfs(string, row-1,col)            
                dfs(string, row,col+1)            
                dfs(string, row+1,col)            
                dfs(string, row,col-1)
            elif self.wordDict.startsWith(string):
                dfs(string, row-1,col)            
                dfs(string, row,col+1)            
                dfs(string, row+1,col)            
                dfs(string, row,col-1)

            string = string[:len(string)-1]
            path.remove((row,col))

        for i in range(len(board)):
            for j in range(len(board[0])):
                if self.wordDict.search(board[i][j]):
                    res.add(board[i][j])
                elif self.wordDict.startsWith(board[i][j]):
                    dfs("",i,j)

        return list(res)

