# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def isUnivalTree(self, root: TreeNode | None) -> bool:
        if not(root):
            return None
        val = root.val
        def travel(root,val):
            if not(root):
                return True
            if root.val != val:
                return False
            return travel(root.left,val) and travel(root.right,val)
        return travel(root,val)
