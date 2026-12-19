# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def countNodes(self, root: TreeNode | None) -> int:
            if root is None:
                return 0
            left , right = root , root
            leftheight , rightheight = 0 , 0

            while left:
                leftheight += 1 
                left = left.left

            while right:
                rightheight += 1
                right = right.right

            if leftheight == rightheight:
                return (2** leftheight) - 1
            

            return 1 + self.countNodes(root.left) + self.countNodes(root.right)
            
            