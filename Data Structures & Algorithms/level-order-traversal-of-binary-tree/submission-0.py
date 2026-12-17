# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def levelOrder(self, root: Optional[TreeNode]) -> List[List[int]]:
        
        if not root:
            return []

        levelsList = []
        queue = deque([root])

        while queue:
            temp = []
            for node in list(queue):

                left, right = node.left, node.right
            
                if left: queue.append(left)
                if right: queue.append(right)

                temp.append(queue.popleft().val)

            levelsList.append(temp)
        
        return levelsList
            
            
        