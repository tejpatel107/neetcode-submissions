# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def rightSideView(self, root: Optional[TreeNode]) -> List[int]:
        
        if not root:
            return []

        queue = deque([root])
        rightViewList = []
        while queue:
            temp = []
            for node in list(queue):

                left, right = node.left, node.right
                
                if left: 
                    queue.append(left)
                if right: 
                    queue.append(right)
                temp.append(queue.popleft())
            rightViewList.append(temp.pop().val)
        
        return rightViewList