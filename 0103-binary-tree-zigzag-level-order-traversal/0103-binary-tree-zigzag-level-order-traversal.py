# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def zigzagLevelOrder(self, root: Optional[TreeNode]) -> List[List[int]]:

        if not root:
            return []
        i = 0
        
        queue = deque([root])
        result = []
        while queue:
            levels = []
            
            for _ in range(len(queue)):

                node = queue.popleft()

                levels.append(node.val)

                if node.left:
                    queue.append(node.left)

                if node.right:
                    queue.append(node.right)

            if i % 2 == 0:
                result.append(levels)
            else:
                result.append(levels[::-1])
            i += 1
            
        return result