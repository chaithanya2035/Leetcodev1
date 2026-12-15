# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def rangeSumBST(self, root: TreeNode | None, low: int, high: int) -> int:
        if not root:
            return 0

        def sum_of_nodes(root, sum1, low, high):
            if not root:
                return 0

            if low <= root.val <= high:
                sum1 += root.val

            sum1 += sum_of_nodes(root.left, 0, low, high)
            sum1 += sum_of_nodes(root.right, 0, low, high)

            return sum1

        return sum_of_nodes(root, 0, low, high)
