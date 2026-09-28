class Solution:
    def maxDepth(self, s: str) -> int:
        count = ans = 0
        for i in s:
            if i == '(':
                count += 1
                if ans < count:
                    ans = count
            if i == ')':
                count -= 1
        return ans