class Solution:
    def countComponents(self, n: int, edges: List[List[int]]) -> int:
        
        graph = { i : [] for i in range(n)}

        for n1,n2 in edges:
            graph[n1].append(n2)
            graph[n2].append(n1)

        visited = set()
        def dfs(node):

            if node in visited:
                return 

            visited.add(node)
            for neighbor in graph[node]:
                dfs(neighbor)
            return False

        res = 0
        for node in range(n):
            if node not in visited:
                dfs(node)
                res += 1

        return res
