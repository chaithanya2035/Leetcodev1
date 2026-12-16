# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def kthSmallest(self, root: TreeNode | None, k: int) -> int:
        result = []
        def travel(root):
            if not root:
                return
            travel(root.left)
            result.append(root.val)
            travel(root.right)

        travel(root)
        return result[k-1]


        
