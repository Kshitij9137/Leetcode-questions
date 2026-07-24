# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def kthSmallest(self, root: Optional[TreeNode], k: int) -> int:
        ans = []
        def Inorder(root):
            if not root:
                return 0
            Inorder(root.left)
            nonlocal ans
            ans.append(root.val)
            Inorder(root.right)
        Inorder(root)
        return ans[k-1]