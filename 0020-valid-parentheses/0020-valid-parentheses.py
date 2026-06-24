class Solution:
    def isValid(self, s: str) -> bool:
        stack = []
        mapp = {
            ')' : '(',
            '}' : '{',
            ']' : '['
        }
        for a in s:
            if a in '({[':
                stack.append(a)
            else:
                if not stack:
                    return False
                if stack.pop() != mapp[a]:
                    return False
        return len(stack) == 0
