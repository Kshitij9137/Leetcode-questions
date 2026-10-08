class Solution:
    def removeOuterParentheses(self, s: str) -> str:
        temp = 0
        t = False
        ans = ''
        for i in s:
            if temp == 0 and i == '(' and t == False:
                t = True
                continue
            if temp == 0 and i == ')' and t == True:
                t = False
                continue
            if i == '(':
                temp += 1
            if i == ')':
                temp -= 1
            ans += i
        return ans