# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def kthSmallest(self, root: Optional[TreeNode], k: int) -> int:
        
        def inorder(root, nodes):
            
            if not root:
                return

            inorder(root.left,nodes)
            nodes.append(root)
            inorder(root.right,nodes)

        nodes = []
        inorder(root,nodes)
        return nodes[k-1].val