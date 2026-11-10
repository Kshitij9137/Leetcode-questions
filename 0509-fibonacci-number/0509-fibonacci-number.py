class Solution:
    def fib(self, n: int) -> int:
        t0 = 0
        t1 = 1
        ans = 0
        if n == 0:
            return 0
        if n == 1:
            return 1
        for _ in range(2,n+1):
            ans = t0 + t1
            t0 = t1
            t1 = ans
        return ans
