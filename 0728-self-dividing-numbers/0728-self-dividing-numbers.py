class Solution:
    def selfDividingNumbers(self, left: int, right: int) -> list[int]:
        def f(n):
            num = n
            while num > 0:
                temp = num % 10
                if temp == 0:
                    return False
                if n % temp != 0:
                    return False
                num = num // 10 
            return True
        ans = []
        for i in range(left, right + 1):
            if f(i):
                ans.append(i)
        return ans