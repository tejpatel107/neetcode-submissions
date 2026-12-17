class Solution:
    def findRedundantConnection(self, edges: List[List[int]]) -> List[int]:
        
        graph = {i : [] for i in range(1,len(edges)+1)}

        visited = set()
        def dfs(node,prev):

            if node in visited:
                return True

            visited.add(node)
            for neighbor in graph[node]:
                if neighbor == prev:
                    continue
                
                if dfs(neighbor, node):
                    return True
            
            return False

        for n1,n2 in edges:

            graph[n1].append(n2)
            graph[n2].append(n1)
            visited.clear()
            if dfs(n1,n2):
                return [n1,n2]
                