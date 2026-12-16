# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def sumOfLeftLeaves(self, root: TreeNode | None) -> int:

        def travel(root,sum2,isleft):
            if not root:
                return 0

            if not root.left and not root.right:
                if isleft:
                    sum2+= root.val
                return sum2

            sum2 += travel(root.left,0,True) 
            sum2 += travel(root.right,0,False)

            return sum2

        return travel(root,0,False)

