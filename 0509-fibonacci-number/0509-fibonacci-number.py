class Solution:
    def fib(self, n: int) -> int:
        def DP(n,arr):
            if n <= 1: 
                return n
            if arr[n] != -1:
                return arr[n]
            return DP(n-1, arr) + DP(n-2,arr)
        arr = [-1 for x in range(n+1)]
        return DP(n,arr)
