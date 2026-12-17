# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def maxDepth(self, root: Optional[TreeNode]) -> int:
        
        def depth(root):
            
            if not root:
                return 0
            elif root.left and root.right:
                return max(1 + depth(root.left), 1 + depth(root.right))
            elif root.left:
                return 1 + depth(root.left)
            elif root.right:
                return 1 + depth(root.right)
            elif (not root.left and not root.right):
                return 1

        return depth(root)