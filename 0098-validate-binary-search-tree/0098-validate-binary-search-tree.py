# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def isValidBST(self, root: Optional[TreeNode]) -> bool:
        self.ans = []
        def inorder(node):
            if not node:
                return
            inorder(node.left)
            self.ans.append(node.val)
            inorder(node.right)

        inorder(root)
        
        for i in range(1, len(self.ans)):
            if self.ans[i] <= self.ans[i - 1]:
                return False

        return True