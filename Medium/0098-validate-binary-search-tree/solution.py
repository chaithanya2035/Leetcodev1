# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def isValidBST(self, root: TreeNode | None) -> bool:
        def check(root,low,high):
            if root is None:
                return True
            if (root.left and root.val<=root.left.val) or (root.right and root.val>=root.right.val):
                return False
            if root.val <= low or root.val >= high:
                return False
            return check(root.left,low,root.val) and check(root.right,root.val,high)

        return check(root,float("-inf"),float("inf"))
        
