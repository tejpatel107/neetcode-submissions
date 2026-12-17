"""
# Definition for a Node.
class Node:
    def __init__(self, val = 0, neighbors = None):
        self.val = val
        self.neighbors = neighbors if neighbors is not None else []
"""

class Solution:
    def cloneGraph(self, node: Optional['Node']) -> Optional['Node']:
        
        if not node:
            return

        nodeMap = {node : Node(node.val)}

        def dfs(node, cloneNode):

            for neighbor in node.neighbors:
                
                if neighbor not in nodeMap:
                    clonedNeighbor = Node(neighbor.val)
                    cloneNode.neighbors.append(clonedNeighbor)
                    nodeMap[neighbor] = clonedNeighbor
                    dfs(neighbor, clonedNeighbor)
                else:
                    cloneNode.neighbors.append(nodeMap[neighbor])
                    # dfs(neighbor, nodeMap[neighbor])

        dfs(node,nodeMap[node])
        return nodeMap[node]
                    
