# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def rightSideView(self, root: TreeNode | None) -> list[int]:
        if not(root):
            return []
        q = []
        res = []
        q.append(root)
        while q:
            l = []
            for i in range(len(q)):
                data = q.pop(0)
                l.append(data.val)
                if data.left:
                    q.append(data.left)
                if data.right:
                    q.append(data.right)
            res.append(l[-1])

        return res
