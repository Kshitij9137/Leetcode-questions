# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def isSymmetric(self, root: Optional[TreeNode]) -> bool:

        p = root.left
        q = root.right

        def fun(p,q):

            if not p and not q:
                return True 
            if not p or not q:
                return False
            if p.val != q.val:
                return False

            return fun(p.left, q.right) and fun(p.right, q.left)

        return fun(p,q)
        